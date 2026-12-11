import pytest

from __PKG__.core import Items


def test_add_remove_and_reload(items, data_home):
    items.add("  first ")
    items.add("second")
    assert items.all() == ["first", "second"]
    assert items.remove(0) == "first"
    assert Items(data_home).all() == ["second"]  # saved to disk


def test_rejects_bad_input(items):
    with pytest.raises(ValueError):
        items.add("   ")
    with pytest.raises(IndexError):
        items.remove(3)
