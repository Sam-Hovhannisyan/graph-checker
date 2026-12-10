import itertools
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from graph_tool.core import analyze_details
from graph_tool.report import inspect_details, inspect_text

ROOT = Path(__file__).resolve().parents[1]


class GraphTests(unittest.TestCase):
    def test_every_graph_up_to_five_vertices(self):
        for n in range(6):
            pairs = list(itertools.combinations(range(n), 2))
            for mask in range(1 << len(pairs)):
                with self.subTest(vertices=n, mask=mask):
                    graph = {v: set() for v in range(n)}
                    groups = [{v} for v in graph]
                    edges = [edge for i, edge in enumerate(pairs) if mask & (1 << i)]
                    has_cycle = False
                    for u, v in edges:
                        graph[u].add(v)
                        graph[v].add(u)
                        left = next(group for group in groups if u in group)
                        right = next(group for group in groups if v in group)
                        if left is right:
                            has_cycle = True
                        else:
                            groups.remove(right)
                            left.update(right)
                    result = analyze_details(graph)
                    self.assertEqual((result.vertices, result.edges, result.components),
                                     (n, len(edges), len(groups)))
                    self.assertEqual(result.tree, len(groups) == 1 and not has_cycle)
                    possible = any(all(bits[u] != bits[v] for u, v in edges)
                                   for bits in itertools.product((0, 1), repeat=n))
                    self.assertEqual(result.sides is not None, possible)
                    if possible:
                        left, right = map(set, result.sides)
                        self.assertEqual(left | right, set(graph))
                        self.assertFalse(left & right)
                        self.assertTrue(all((u in left) != (v in left) for u, v in edges))
                        self.assertFalse(result.odd_cycle)
                    else:
                        cycle = result.odd_cycle
                        self.assertEqual(cycle[0], cycle[-1])
                        self.assertEqual(len(set(cycle)), len(cycle) - 1)
                        self.assertEqual((len(cycle) - 1) % 2, 1)
                        self.assertTrue(all(v in graph[u] for u, v in zip(cycle, cycle[1:])))

    def test_invalid_files(self):
        invalid = [b'', b'\xff', b'{"vertices":[], "vertices":[], "edges":[]}', b'[]',
                   b'{"vertices":[]}', b'{"vertices":[],"edges":[],"extra":1}']
        for vertices, edges in [
            ([True], []), ([1.0], []), ([1, 1], []), ([' '], []), ({}, []), ([], None),
            ([1], [[True, 1]]), ([1], [[1, 2]]), ([1], [[1, 1]]), ([1], [[1]]),
            ([1, 2], [[1, 2], [2, 1]]), ([1], [[[], 1]]),
        ]:
            invalid.append(json.dumps(dict(vertices=vertices, edges=edges)).encode())
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'graph.json'
            with self.assertRaises(ValueError):
                inspect_details(path)
            for data in invalid:
                with self.subTest(data=data), self.assertRaises(ValueError):
                    path.write_bytes(data)
                    inspect_details(path)

    def test_mixed_labels_and_bom(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'graph.json'
            path.write_text('{"vertices":[1,"1","Ա"],"edges":[[1,"1"]]}', encoding='utf-8-sig')
            _, result = inspect_details(path)
            self.assertEqual(result.sides, ([1, 'Ա'], ['1']))

    def test_inspect_json_text(self):
        graph, result = inspect_text('{"vertices":[1,2,3],"edges":[[1,2],[2,3]]}')
        self.assertEqual(graph, {1: {2}, 2: {1, 3}, 3: {2}})
        self.assertTrue(result.tree)
        for text in ('{', '[]', '{"vertices":[1],"edges":[[1,1]]}',
                     '{"vertices":[],"vertices":[],"edges":[]}'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                inspect_text(text)

    def test_deep_path(self):
        graph = {v: {u for u in (v-1, v+1) if 0 <= u < 10000} for v in range(10000)}
        result = analyze_details(graph)
        self.assertTrue(result.tree)
        self.assertEqual(tuple(map(len, result.sides)), (5000, 5000))

    def test_cli_examples(self):
        for path in sorted((ROOT / 'examples').rglob('*.json')):
            with self.subTest(file=path.name):
                run = subprocess.run([sys.executable, '-B', str(ROOT / 'graph_check.py'), str(path)],
                                     capture_output=True, text=True, encoding='utf-8')
                invalid = path.parent.name == 'invalid'
                self.assertEqual(run.returncode, int(invalid))
                if invalid:
                    self.assertIn('Սխալ', run.stderr)
                    self.assertFalse(run.stdout)
                else:
                    self.assertIn('Կապակցված բաղադրիչներ', run.stdout)
                    if path.stem in {'pentagon', 'triangle-and-isolate'}:
                        self.assertIn('Կենտ ցիկլ', run.stdout)
