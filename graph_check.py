import argparse
import sys
from pathlib import Path

from graph_tool import i18n
from graph_tool.i18n import t
from graph_tool.report import describe, inspect_details


def use_utf8_output():
    for stream in (sys.stdout, sys.stderr):
        if stream is not None and hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def main():
    use_utf8_output()
    # The language must be known before the help texts are built.
    early = argparse.ArgumentParser(add_help=False)
    early.add_argument("--lang", choices=sorted(i18n.LANGUAGES))
    known, _ = early.parse_known_args()
    wants_gui = known.lang is None and ("--gui" in sys.argv or len(sys.argv) == 1)
    i18n.set_language(known.lang or (i18n.load_preference() if wants_gui else None) or i18n.DEFAULT)

    parser = argparse.ArgumentParser(description=t("cli_description"))
    parser.add_argument("file", nargs="?", type=Path, help=t("cli_file_help"))
    parser.add_argument("--gui", action="store_true", help=t("cli_gui_help"))
    parser.add_argument("--lang", choices=sorted(i18n.LANGUAGES), help=t("cli_lang_help"))
    args = parser.parse_args()
    if args.gui or args.file is None:
        try:
            from graph_tool.gui import launch
        except ImportError as exc:
            if exc.name not in {"tkinter", "_tkinter"}:
                raise
            print(t("tk_missing"), file=sys.stderr)
            return 1
        return launch(args.file)

    try:
        _, result = inspect_details(args.file)
    except ValueError as exc:
        print(t("error_prefix", message=exc), file=sys.stderr)
        return 1
    print(describe(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
