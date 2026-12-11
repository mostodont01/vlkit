"""The QML module loads and every component works (headless)."""

import os
from pathlib import Path

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
pytest.importorskip("PySide6.QtQuick")

import vlkit  # noqa: E402
from PySide6.QtCore import QObject  # noqa: E402

GALLERY = Path(vlkit.__file__).parent / "gallery" / "Gallery.qml"


def test_qmldir_lists_every_component():
    qmldir = (vlkit.QML_DIR / "VLKit" / "qmldir").read_text()
    for qml in (vlkit.QML_DIR / "VLKit").glob("*.qml"):
        assert qml.name in qmldir, f"{qml.name} missing from qmldir"


def test_components_hardcode_no_theme_colours():
    theme = (vlkit.QML_DIR / "VLKit" / "Theme.qml").read_text()
    for qml in (vlkit.QML_DIR / "VLKit").glob("V*.qml"):
        text = qml.read_text()
        for colour in ("#17191d", "#202329", "#72a7ff", "#e3e7ed", "#3b6fd4"):
            assert colour not in text, f"{qml.name} hard-codes {colour}; use Theme"
    assert "pragma Singleton" in theme


def test_gallery_loads_and_toast_shows(qapp, qtbot):
    from PySide6.QtCore import QtMsgType, qInstallMessageHandler

    warnings = []

    def handler(kind, ctx, msg):
        if kind != QtMsgType.QtDebugMsg and "qml" in (ctx.category or "") + msg.lower():
            warnings.append(msg)

    old = qInstallMessageHandler(handler)
    try:
        engine = vlkit.create_engine(GALLERY)
    finally:
        qInstallMessageHandler(old)
    assert engine.rootObjects(), "Gallery.qml failed to load"
    root = engine.rootObjects()[0]
    root.findChild(QObject, "primary").clicked.emit()
    toast = [c for c in root.findChildren(QObject) if c.property("text") == "Primary clicked"]
    assert toast and toast[0].property("opacity") == 1
    assert not warnings, warnings
    engine.deleteLater()


def test_create_engine_parents_context_objects(qapp):
    obj = QObject()
    engine = vlkit.create_engine(GALLERY, {"helper": obj})
    assert obj.parent() is engine
    engine.deleteLater()
