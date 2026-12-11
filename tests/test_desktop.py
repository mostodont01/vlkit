from vlkit import desktop


def test_install_and_uninstall(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    icon = tmp_path / "i.svg"
    icon.write_text("<svg/>")
    path = desktop.install("demo-app", "Demo App", module="demo_app", icon=icon,
                           python="/usr/bin/python3", comment="Just a demo")
    text = path.read_text()
    assert 'Exec="/usr/bin/python3" -m demo_app app' in text
    assert "Name=Demo App" in text and "Comment=Just a demo" in text and "Icon=demo-app" in text
    assert (tmp_path / "icons/hicolor/scalable/apps/demo-app.svg").exists()
    desktop.uninstall("demo-app")
    assert not path.exists()
    assert not (tmp_path / "icons/hicolor/scalable/apps/demo-app.svg").exists()
