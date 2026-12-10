"""Shared file diagnostics and graph reports for both interfaces."""

import json

from .core import analyze_details, parse_graph_text, read_graph
from .i18n import LocalizedError, t


def inspect_details(path):
    try:
        graph = read_graph(path)
    except json.JSONDecodeError as exc:
        raise LocalizedError("err_json", line=exc.lineno, column=exc.colno) from exc
    except UnicodeDecodeError as exc:
        raise LocalizedError("err_encoding") from exc
    except OSError as exc:
        raise LocalizedError("err_read", detail=str(exc)) from exc
    except RecursionError as exc:
        raise LocalizedError("err_depth") from exc
    return graph, analyze_details(graph)


def inspect_text(text):
    try:
        graph = parse_graph_text(text)
    except json.JSONDecodeError as exc:
        raise LocalizedError("err_json", line=exc.lineno, column=exc.colno) from exc
    except RecursionError as exc:
        raise LocalizedError("err_depth") from exc
    return graph, analyze_details(graph)


def inspect_file(path):
    graph, result = inspect_details(path)
    return graph, result.tree, result.sides


def format_report(tree, sides):
    lines = [
        t("is_tree" if tree else "not_tree"),
        t("is_bipartite" if sides is not None else "not_bipartite"),
    ]
    if sides is not None:
        for name, side in zip(("A", "B"), sides):
            members = ", ".join(json.dumps(v, ensure_ascii=False) for v in side)
            members = members.encode("utf-8", errors="backslashreplace").decode("utf-8")
            lines.append(f"{name} = {{{members}}}")
    return "\n".join(lines)


def describe(result):
    lines = [format_report(result.tree, result.sides),
             t("counts", vertices=result.vertices, edges=result.edges, components=result.components)]
    if result.vertices == 0:
        lines.append(t("empty_not_tree"))
    elif result.components > 1:
        lines.append(t("disconnected"))
    elif not result.tree:
        lines.append(t("has_cycle"))
    if result.odd_cycle:
        labels = (json.dumps(v, ensure_ascii=False) for v in result.odd_cycle)
        route = " → ".join(labels).encode("utf-8", "backslashreplace").decode("utf-8")
        lines.append(t("odd_cycle", length=len(result.odd_cycle) - 1, route=route))
    return "\n".join(lines)
