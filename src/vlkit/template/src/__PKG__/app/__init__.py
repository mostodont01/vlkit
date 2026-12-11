"""The desktop app:  __NAME__ app   (PySide6 + QML, VL's theme via vlkit)."""

from pathlib import Path

QML_DIR = Path(__file__).parent / "qml"


def run(argv: list[str] | None = None, items=None) -> int:
    import vlkit

    from .. import APP_ID, ICON, TITLE
    from .backend import Backend

    backend = Backend(items)
    return vlkit.run_app(QML_DIR / "Main.qml", TITLE, APP_ID, ICON, context={"app": backend},
                         argv=argv)
