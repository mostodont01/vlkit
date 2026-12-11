from __PKG__.cli import main


def test_add_list_remove(capsys):
    assert main(["add", "buy", "milk"]) == 0
    assert main(["list"]) == 0
    assert "buy milk" in capsys.readouterr().out
    assert main(["remove", "1"]) == 0
    assert main(["remove", "1"]) == 1  # nothing left


def test_install_desktop(tmp_path):
    assert main(["install-desktop"]) == 0
    entry = tmp_path / "xdg" / "applications" / "__NAME__.desktop"
    assert "Name=__TITLE__" in entry.read_text()
    assert main(["install-desktop", "--uninstall"]) == 0
    assert not entry.exists()
