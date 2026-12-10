"""Shared file diagnostics and graph reports for both interfaces."""

import json

from .core import analyze_details, parse_graph_text, read_graph


def inspect_details(path):
    try:
        graph = read_graph(path)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Անվավեր JSON՝ տող {exc.lineno}, սյուն {exc.colno}։") from exc
    except UnicodeDecodeError as exc:
        raise ValueError("Ֆայլի կոդավորումը պետք է լինի UTF-8։") from exc
    except OSError as exc:
        raise ValueError(f"Չհաջողվեց կարդալ ֆայլը՝ {exc}։") from exc
    except RecursionError as exc:
        raise ValueError("JSON տվյալները չափազանց խորը ներդրված են։") from exc
    return graph, analyze_details(graph)


def inspect_text(text):
    try:
        graph = parse_graph_text(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Անվավեր JSON՝ տող {exc.lineno}, սյուն {exc.colno}։") from exc
    except RecursionError as exc:
        raise ValueError("JSON տվյալները չափազանց խորը ներդրված են։") from exc
    return graph, analyze_details(graph)


def inspect_file(path):
    graph, result = inspect_details(path)
    return graph, result.tree, result.sides


def format_report(tree, sides):
    lines = [
        "Գրաֆը ծառ է։" if tree else "Գրաֆը ծառ չէ։",
        "Գրաֆը երկկողմանի է։" if sides is not None else "Գրաֆը երկկողմանի չէ։",
    ]
    if sides is not None:
        for name, side in zip(("A", "B"), sides):
            members = ", ".join(json.dumps(v, ensure_ascii=False) for v in side)
            members = members.encode("utf-8", errors="backslashreplace").decode("utf-8")
            lines.append(f"{name} = {{{members}}}")
    return "\n".join(lines)


def describe(result):
    lines = [format_report(result.tree, result.sides),
             f"Գագաթներ՝ {result.vertices} · Կողեր՝ {result.edges} · Կապակցված բաղադրիչներ՝ {result.components}"]
    if result.vertices == 0:
        lines.append("Դատարկ գրաֆը ծառ չէ։")
    elif result.components > 1:
        lines.append("Ծառը պետք է լինի կապակցված։ Այս գրաֆը կապակցված չէ։")
    elif not result.tree:
        lines.append("Կապակցված գրաֆը ցիկլ է պարունակում։")
    if result.odd_cycle:
        labels = (json.dumps(v, ensure_ascii=False) for v in result.odd_cycle)
        route = " → ".join(labels).encode("utf-8", "backslashreplace").decode("utf-8")
        lines.append(f"Կենտ ցիկլ ({len(result.odd_cycle) - 1} կող)՝ {route}")
    return "\n".join(lines)
