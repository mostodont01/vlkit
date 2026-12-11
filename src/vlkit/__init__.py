"""VL-style kit for PySide6 + QML apps.

    import vlkit
    vlkit.run_app(QML_DIR / "Main.qml", title="My App", app_id="my-app", icon=ICON,
                  context={"app": backend})

In QML:  import VLKit   (Theme, VWindow, VButton, VTextField, VPanel, Toast)
"""

import sys
from pathlib import Path

__version__ = "0.1.0"

QML_DIR = Path(__file__).parent / "qml"
TEMPLATE_DIR = Path(__file__).parent / "template"


def qml_import_path() -> str:
    """The folder to add to a QML engine's import path so `import VLKit` works."""
    return str(QML_DIR)


def create_engine(main_qml, context: dict | None = None):
    """A QQmlApplicationEngine that knows VLKit, with context properties set, Main.qml loaded.

    Context objects without a parent are parented to the engine, so on shutdown
    the QML goes first and no binding sees a missing object.
    """
    from PySide6.QtCore import QObject, QUrl
    from PySide6.QtQml import QQmlApplicationEngine

    engine = QQmlApplicationEngine()
    engine.addImportPath(qml_import_path())
    for name, value in (context or {}).items():
        if isinstance(value, QObject) and value.parent() is None:
            value.setParent(engine)
        engine.rootContext().setContextProperty(name, value)
    engine.load(QUrl.fromLocalFile(str(main_qml)))
    return engine


def setup_qt(title: str, app_id: str, icon=None, argv=None):
    """The QGuiApplication with VL's defaults (Fusion style, quiet Wayland warnings)."""
    from PySide6.QtCore import QLoggingCategory
    from PySide6.QtGui import QGuiApplication, QIcon
    from PySide6.QtQuickControls2 import QQuickStyle

    QLoggingCategory.setFilterRules("qt.qpa.wayland.textinput=false\nqt.multimedia.*=false")
    QQuickStyle.setStyle("Fusion")
    app = QGuiApplication.instance() or QGuiApplication(argv if argv is not None else sys.argv)
    app.setApplicationName(title)
    app.setDesktopFileName(app_id)  # matches <app_id>.desktop, so the dock shows the right icon
    if icon:
        app.setWindowIcon(QIcon(str(icon)))
    return app


def run_app(main_qml, title: str, app_id: str, icon=None, context: dict | None = None,
            argv=None, on_quit=None) -> int:
    """Start the app and run it until the window closes. Returns the exit code."""
    app = setup_qt(title, app_id, icon, argv)
    engine = create_engine(main_qml, context)
    if not engine.rootObjects():
        return 1
    if on_quit:
        app.aboutToQuit.connect(on_quit)
    return app.exec()


def main() -> None:
    from .cli import main as cli_main

    sys.exit(cli_main())
