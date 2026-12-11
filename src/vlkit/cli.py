"""vlkit new NAME | vlkit gallery | vlkit path"""

import argparse
import datetime
import re
import shutil
import subprocess
import sys
from pathlib import Path

from . import QML_DIR, TEMPLATE_DIR

VLKIT_GIT = 'vlkit = { git = "https://github.com/mostodont01/vlkit" }'
RENAMES = {"gitignore": ".gitignore", "github": ".github"}  # hidden files don't ship in the wheel
NAME_RE = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")


def names(name: str, title: str | None, description: str | None) -> dict:
    if not NAME_RE.match(name):
        raise ValueError(f"'{name}': use lowercase letters, digits and dashes (e.g. my-app)")
    pkg = name.replace("-", "_")
    return {
        "__NAME__": name,
        "__PKG__": pkg,
        "__ENV__": pkg.upper(),
        "__TITLE__": title or name.replace("-", " ").title(),
        "__DESCRIPTION__": description or "A PySide6 + QML app.",
        "__YEAR__": str(datetime.date.today().year),
    }


def render(text: str, values: dict) -> str:
    for key, value in values.items():
        text = text.replace(key, value)
    return text


def create(dest: Path, values: dict, vlkit_path: Path | None = None) -> Path:
    """Copy the template to dest with every placeholder filled in."""
    if dest.exists() and any(dest.iterdir()):
        raise FileExistsError(f"{dest} exists and is not empty")
    source = (f'vlkit = {{ path = "{vlkit_path.resolve()}", editable = true }}'
              if vlkit_path else VLKIT_GIT)
    values = {**values, "__VLKIT_SOURCE__": source}
    for src in sorted(TEMPLATE_DIR.rglob("*")):
        if "__pycache__" in src.parts or src.is_dir():
            continue
        rel = src.relative_to(TEMPLATE_DIR)
        parts = [RENAMES.get(p, p) if i == 0 else p for i, p in enumerate(rel.parts)]
        out = dest / render(str(Path(*parts)), values)
        out.parent.mkdir(parents=True, exist_ok=True)
        try:
            out.write_text(render(src.read_text("utf-8"), values), "utf-8")
        except UnicodeDecodeError:
            shutil.copyfile(src, out)
    return dest


def _run(cmd: list[str], cwd: Path) -> bool:
    print("$", " ".join(cmd))
    return subprocess.run(cmd, cwd=cwd).returncode == 0


def cmd_new(args) -> int:
    try:
        values = names(args.name, args.title, args.description)
        dest = Path(args.dir or ".") / args.name
        create(dest, values, Path(args.vlkit_path) if args.vlkit_path else None)
    except (ValueError, FileExistsError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    print(f"Created {values['__TITLE__']} in {dest}")
    if not args.no_sync and shutil.which("uv"):
        _run(["uv", "sync"], dest)
    if not args.no_git and shutil.which("git"):
        _run(["git", "init", "-q", "-b", "main"], dest)
        _run(["git", "add", "-A"], dest)
        _run(["git", "commit", "-q", "-m", f"Start {values['__TITLE__']} from the vlkit template"], dest)
    print(f"\nNext:\n  cd {dest}\n  uv run pytest\n  uv run {args.name} app")
    return 0


def cmd_gallery(args) -> int:
    from . import run_app

    return run_app(Path(__file__).parent / "gallery" / "Gallery.qml", "VLKit gallery", "vlkit-gallery")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="vlkit", description="VL-style kit for PySide6 + QML apps.")
    sub = p.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new", help="create a new app from the template")
    n.add_argument("name", help="project / command name, e.g. my-app")
    n.add_argument("--title", help='window and menu title (default from the name: "My App")')
    n.add_argument("--description", help="one line: what the app does")
    n.add_argument("--dir", help="parent folder (default: current folder)")
    n.add_argument("--vlkit-path", help="use a local vlkit checkout instead of GitHub")
    n.add_argument("--no-git", action="store_true", help="don't git init + commit")
    n.add_argument("--no-sync", action="store_true", help="don't run uv sync")
    sub.add_parser("gallery", help="show every component in a window")
    sub.add_parser("path", help="print the QML import path (for qmlls / Qt Creator)")
    args = p.parse_args(argv)
    if args.cmd == "new":
        return cmd_new(args)
    if args.cmd == "gallery":
        return cmd_gallery(args)
    print(QML_DIR)
    return 0
