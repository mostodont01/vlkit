"""__NAME__ [app | list | add TEXT | remove N | install-desktop [--uninstall]]"""

import argparse

from . import APP_ID, ICON, TITLE
from .core import Items


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="__NAME__", description="__DESCRIPTION__")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("app", help="open the desktop app (default)")
    sub.add_parser("list", help="print the items")
    a = sub.add_parser("add", help="add an item")
    a.add_argument("text", nargs="+")
    r = sub.add_parser("remove", help="remove item N (from list)")
    r.add_argument("n", type=int)
    d = sub.add_parser("install-desktop", help="add the app to the app menu")
    d.add_argument("--uninstall", action="store_true")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    cmd = args.cmd or "app"
    if cmd == "app":
        from .app import run

        return run()
    if cmd == "install-desktop":
        from vlkit import desktop

        if args.uninstall:
            desktop.uninstall(APP_ID)
            print(f"Removed {TITLE} from the app menu.")
        else:
            path = desktop.install(APP_ID, TITLE, module="__PKG__", icon=ICON,
                                   comment="__DESCRIPTION__")
            print(f"Added {TITLE} to the app menu ({path}).")
        return 0
    items = Items()
    if cmd == "list":
        for i, item in enumerate(items.all(), 1):
            print(f"{i:3}  {item}")
        return 0
    try:
        if cmd == "add":
            print("Added:", items.add(" ".join(args.text)))
        elif cmd == "remove":
            print("Removed:", items.remove(args.n - 1))
    except (ValueError, IndexError) as e:
        print(f"error: {e}")
        return 1
    return 0
