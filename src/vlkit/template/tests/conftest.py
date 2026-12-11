import pytest

from __PKG__.core import Items


@pytest.fixture(autouse=True)
def data_home(tmp_path, monkeypatch):
    """Every test gets its own empty data folder, never the real one."""
    monkeypatch.setenv("__ENV___HOME", str(tmp_path / "data"))
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "xdg"))
    return tmp_path / "data"


@pytest.fixture
def items(data_home):
    return Items(data_home)
