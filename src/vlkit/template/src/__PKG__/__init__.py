"""__DESCRIPTION__"""

from pathlib import Path

APP_ID = "__NAME__"
TITLE = "__TITLE__"
ICON = Path(__file__).parent / "assets" / "icon.svg"


def main() -> None:
    import sys

    from .cli import main as cli_main

    sys.exit(cli_main())
