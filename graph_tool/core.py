"""Read and analyze simple undirected graphs."""

import json
from collections import deque
from dataclasses import dataclass
from typing import Optional, Tuple

from .i18n import LocalizedError


def valid_vertex(value):
    # JSON-ի true և false արժեքները Python-ում նաև int են համարվում։
    return type(value) is int or (isinstance(value, str) and bool(value.strip()))


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise LocalizedError("err_duplicate_key", field=repr(key))
        result[key] = value
    return result


def validate_graph(data):
    if not isinstance(data, dict) or set(data) != {"vertices", "edges"}:
        raise LocalizedError("err_object")
    if not isinstance(data["vertices"], list) or not isinstance(data["edges"], list):
        raise LocalizedError("err_lists")

    neighbors = {}
    for index, vertex in enumerate(data["vertices"], start=1):
        if not valid_vertex(vertex):
            raise LocalizedError("err_vertex", index=index)
        if vertex in neighbors:
            raise LocalizedError("err_vertex_duplicate", index=index)
        neighbors[vertex] = set()

    for index, edge in enumerate(data["edges"], start=1):
        if not isinstance(edge, list) or len(edge) != 2:
            raise LocalizedError("err_edge_pair", index=index)
        if any(not valid_vertex(v) or v not in neighbors for v in edge):
            raise LocalizedError("err_edge_unknown", index=index)
        left, right = edge
        if left == right:
            raise LocalizedError("err_edge_loop", index=index)
        if right in neighbors[left]:
            raise LocalizedError("err_edge_duplicate", index=index)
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
