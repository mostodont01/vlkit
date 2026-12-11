"""The desktop app, headless (QT_QPA_PLATFORM=offscreen)."""

import os

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
pytest.importorskip("PySide6.QtQuick")

import vlkit  # noqa: E402
from PySide6.QtCore import QObject  # noqa: E402

from __PKG__.app import QML_DIR  # noqa: E402
from __PKG__.app.backend import Backend  # noqa: E402


@pytest.fixture
def window(qapp, items):
    backend = Backend(items)
    engine = vlkit.create_engine(QML_DIR / "Main.qml", {"app": backend})
    assert engine.rootObjects(), "Main.qml failed to load"
    yield engine.rootObjects()[0], backend, items
    engine.deleteLater()


def test_add_from_the_ui(window, qtbot):
    root, backend, items = window
    root.findChild(QObject, "input").setProperty("text", "from the UI")
    root.findChild(QObject, "addButton").clicked.emit()
    assert items.all() == ["from the UI"]
    qtbot.waitUntil(lambda: root.findChild(QObject, "list").property("count") == 1)


def test_empty_add_shows_a_message(window, qtbot):
    _, backend, items = window
    with qtbot.waitSignal(backend.message) as sig:
        backend.add("  ")
    assert sig.args == ["Type something first"] and items.all() == []
