"""Builds the terminal command of an analysis, so that every analysis has the same subcommands.

    uv run <analysis_name> list
    uv run <analysis_name> clean
    uv run <analysis_name> analyze <part>
    uv run <analysis_name> figures <figure>
"""

import argparse
import webbrowser
from importlib import import_module


def show_list(name, parts):
    print(f"uv run {name} clean\n    Cleans the raw data (run this first)")
    for part, details in parts.items():
        print(f"\nuv run {name} analyze {part}\n    {details['about']}")
        for figure, about in details["figures"].items():
            print(f"uv run {name} figures {figure}\n    {about}")


def run_command(name, parts):
    """Run the subcommand typed in the terminal.

    name is the analysis name, which is also its folder name. parts is: part of the analysis ->
    {"about": what it does, "figures": {figure: what it shows}}.
    "analyze <part>" runs main() in commands/<name>/<part>.py, and
    "figures <figure>" runs the function called <figure> in commands/<name>/figures.py.
    """
    parser = argparse.ArgumentParser(prog=name)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("list", help="show every command")
    actions.add_parser("clean", help="clean the raw data")
    analyze = actions.add_parser("analyze", help="run one part of the analysis and save its figures")
    analyze.add_argument("part", choices=parts)
    figures = actions.add_parser("figures", help="redraw one figure and open it")
    figures.add_argument("figure", choices=[figure for part in parts.values() for figure in part["figures"]])
    args = parser.parse_args()

    # Modules are imported only when needed, so "list" stays fast.
    commands = f"exp_music_props.commands.{name}"
    if args.action == "list":
        show_list(name, parts)
    elif args.action == "clean":
        import_module("exp_music_props.general_utils.clean").main()
    elif args.action == "analyze":
        import_module(f"{commands}.{args.part}").main()
    elif args.action == "figures":
        getattr(import_module(f"{commands}.figures"), args.figure)()


def draw_and_open(plot, table, path):
    """Save one figure and open it."""
    path.parent.mkdir(parents=True, exist_ok=True)
    plot(table, path)
    print(f"Saved {path}")
    webbrowser.open(path.resolve().as_uri())
