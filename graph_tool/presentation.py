"""Diagram layout and printable, self-contained reports."""
import html
import json
import math
from pathlib import Path

from .i18n import t
from .report import describe

TEAL = "#12685e"
AMBER = "#96501d"
RED = "#ab3524"
LIMIT = 16


def display_label(vertex):
    text = json.dumps(vertex, ensure_ascii=False)
    return text.encode("utf-8", "backslashreplace").decode("utf-8")


def diagram(graph, result, width, height, margin=32):
    """Return the same node and edge geometry for the screen and the report."""
    nodes, edges = {}, []
    if not graph or len(graph) > LIMIT:
        return nodes, edges
    side_b = set(result.sides[1]) if result.sides else None
    cycle = result.odd_cycle
    witness = {frozenset(pair) for pair in zip(cycle, cycle[1:])}
    radius = max(0, min(width, height) / 2 - margin) if len(graph) > 1 else 0
    for i, vertex in enumerate(graph):
        angle = math.tau * i / len(graph) - math.pi / 2
        x = width / 2 + radius * math.cos(angle)
        y = height / 2 + radius * math.sin(angle)
        color = "#405269" if side_b is None else (AMBER if vertex in side_b else TEAL)
        label = display_label(vertex)
        if isinstance(vertex, str) and not vertex.isdecimal():
            label = label[1:-1]
        nodes[vertex] = (x, y, color, label if len(label) <= 4 else label[:3] + "…")
        for other in graph[vertex]:
            if other in nodes:
                edges.append((vertex, other, frozenset((vertex, other)) in witness))
    return nodes, edges


def evidence_legend(result):
    if not result.vertices or result.vertices > LIMIT:
        return ""
    if result.odd_cycle:
        return t("legend_odd")
    return t("legend_sides")


def diagram_note(graph):
    return t("diagram_empty") if not graph else t("diagram_limit", limit=LIMIT)


def printable_report(filename, graph, result):
    nodes, edges = diagram(graph, result, 520, 360)
    drawing = []
    if nodes:
        drawing.append('<svg viewBox="0 0 520 360" role="img" aria-label="' + html.escape(t("diagram_label")) + '">')
        for left, right, marked in edges:
            x, y = nodes[left][:2]
            u, v = nodes[right][:2]
            drawing.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{RED if marked else "#82938e"}" stroke-width="{4 if marked else 2}"/>')
        for x, y, fill, label in nodes.values():
            drawing.append(f'<circle cx="{x}" cy="{y}" r="19" fill="{fill}"/>')
            drawing.append(f'<text x="{x}" y="{y+5}" text-anchor="middle" fill="white">{html.escape(label)}</text>')
        drawing.append('</svg><p>' + evidence_legend(result) + '</p>')
    else:
        drawing.append('<p>' + diagram_note(graph) + '</p>')
    return f"""<!doctype html>
<html lang="{t("html_lang")}"><meta charset="utf-8"><title>{html.escape(t("app_title"))}</title>
<style>body{{max-width:52rem;margin:2rem auto;padding:1rem;font:16px/1.6 sans-serif;color:#203846}}
h1{{border-bottom:3px solid #12685e}}svg{{width:100%;max-height:23rem}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}}
@media print{{body{{margin:0}}svg{{break-inside:avoid}}}}</style>
<h1>{html.escape(t("app_title"))}</h1><p>{html.escape(Path(filename).name)}</p>
{''.join(drawing)}<pre>{html.escape(describe(result))}</pre></html>"""
