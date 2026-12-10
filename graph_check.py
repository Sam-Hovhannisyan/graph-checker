"""Ստուգում է JSON ֆայլում տրված պարզ չկողմնորոշված գրաֆը։"""

import argparse
import sys
from pathlib import Path

from graph_tool.core import analyze, read_graph
from graph_tool.report import describe, inspect_details


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Գրաֆը նկարագրող JSON ֆայլի ուղին")
    parser.add_argument("--gui", action="store_true", help="Բացել գրաֆիկական միջերեսը")
    args = parser.parse_args()
    if args.gui or args.file is None:
        try:
            from graph_tool.gui import launch
        except ImportError as exc:
            if exc.name not in {"tkinter", "_tkinter"}:
                raise
            print("Գրաֆիկական միջերեսը պահանջում է Python-ի Tkinter մոդուլը։", file=sys.stderr)
            return 1
        return launch(args.file)

    try:
        _, result = inspect_details(args.file)
    except ValueError as exc:
        print(f"Սխալ․ {exc}", file=sys.stderr)
        return 1
    print(describe(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
