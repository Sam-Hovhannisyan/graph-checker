"""Read and analyze simple undirected graphs."""

import json
from collections import deque
from dataclasses import dataclass
from typing import Optional, Tuple


def valid_vertex(value):
    # JSON-ի true և false արժեքները Python-ում նաև int են համարվում։
    return type(value) is int or (isinstance(value, str) and bool(value.strip()))


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"JSON-ի կրկնվող դաշտ՝ {key!r}։")
        result[key] = value
    return result


def validate_graph(data):
    if not isinstance(data, dict) or set(data) != {"vertices", "edges"}:
        raise ValueError("Սպասվում է JSON օբյեկտ՝ vertices և edges դաշտերով։")
    if not isinstance(data["vertices"], list) or not isinstance(data["edges"], list):
        raise ValueError("vertices և edges դաշտերը պետք է ցուցակներ լինեն։")

    neighbors = {}
    for index, vertex in enumerate(data["vertices"], start=1):
        if not valid_vertex(vertex):
            raise ValueError(f"Գագաթ {index}․ նշեք ամբողջ թիվ կամ ոչ դատարկ անուն։")
        if vertex in neighbors:
            raise ValueError(f"Գագաթ {index}․ այդ գագաթն արդեն նշված է։")
        neighbors[vertex] = set()

    for index, edge in enumerate(data["edges"], start=1):
        if not isinstance(edge, list) or len(edge) != 2:
            raise ValueError(f"Կող {index}․ սպասվում է երկու գագաթից կազմված զույգ։")
        if any(not valid_vertex(v) or v not in neighbors for v in edge):
            raise ValueError(f"Կող {index}․ երկու ծայրերն էլ պետք է նշված լինեն vertices ցուցակում։")
        left, right = edge
        if left == right:
            raise ValueError(f"Կող {index}․ պարզ գրաֆում օղակ չի թույլատրվում։")
        if right in neighbors[left]:
            raise ValueError(f"Կող {index}․ այդ չկողմնորոշված կողն արդեն նշված է։")
        neighbors[left].add(right)
        neighbors[right].add(left)
    return neighbors


def parse_graph_text(text):
    return validate_graph(json.loads(text, object_pairs_hook=unique_fields))


def read_graph(path):
    with path.open(encoding="utf-8-sig") as source:
        return validate_graph(json.load(source, object_pairs_hook=unique_fields))


@dataclass
class Analysis:
    tree: bool
    sides: Optional[Tuple[list, list]]
    vertices: int
    edges: int
    components: int
    odd_cycle: list


def conflict_cycle(left, right, parents):
    """A same-color BFS edge joins vertices at the same depth."""
    left_path, right_path = [left], [right]
    while left_path[-1] != right_path[-1]:
        left_path.append(parents[left_path[-1]])
        right_path.append(parents[right_path[-1]])
    return left_path + right_path[-2::-1] + [left]


def analyze_details(neighbors, on_visit=None):
    colors = {}
    components = 0
    odd_cycle = []
    parents = {}
    for start in neighbors:
        if start in colors:
            continue
        components += 1
        colors[start] = 0
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            if on_visit is not None:
                on_visit(vertex, colors[vertex])
            for other in neighbors[vertex]:
                if other not in colors:
                    colors[other] = 1 - colors[vertex]
                    parents[other] = vertex
                    queue.append(other)
                elif not odd_cycle and colors[other] == colors[vertex]:
                    odd_cycle = conflict_cycle(vertex, other, parents)

    edge_count = sum(len(adjacent) for adjacent in neighbors.values()) // 2
    is_tree = components == 1 and edge_count == len(neighbors) - 1
    sides = None
    if not odd_cycle:
        sides = ([], [])
        for vertex in neighbors:
            sides[colors[vertex]].append(vertex)
    return Analysis(is_tree, sides, len(neighbors), edge_count, components, odd_cycle)


def analyze(neighbors):
    result = analyze_details(neighbors)
    return result.tree, result.sides
