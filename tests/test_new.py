"""vlkit new: the template renders, and the generated app's own tests pass."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from vlkit.cli import create, main, names

ROOT = Path(__file__).resolve().parents[1]


def test_names():
    v = names("my-app", None, None)
    assert v["__PKG__"] == "my_app" and v["__TITLE__"] == "My App" and v["__ENV__"] == "MY_APP"
    for bad in ("MyApp", "my_app", "1app", "my--app", ""):
        with pytest.raises(ValueError):
            names(bad, None, None)


def test_render_fills_every_placeholder(tmp_path):
    dest = create(tmp_path / "demo-app", names("demo-app", "Demo", "Does demo things."))
    files = [p for p in dest.rglob("*") if p.is_file()]
    assert (dest / ".gitignore").is_file() and (dest / ".github/workflows/ci.yml").is_file()
    assert (dest / "src/demo_app/app/qml/Main.qml").is_file()
    for f in files:
        text = f.read_text()
        for key in ("__NAME__", "__PKG__", "__TITLE__", "__DESCRIPTION__", "__ENV__",
                    "__YEAR__", "__VLKIT_SOURCE__"):
            assert key not in text and key not in str(f), f"{key} left in {f}"
    assert "github.com/mostodont01/vlkit" in (dest / "pyproject.toml").read_text()


def test_refuses_non_empty_folder(tmp_path, capsys):
    (tmp_path / "x").mkdir()
    (tmp_path / "x" / "file").write_text("keep me")
    assert main(["new", "x", "--dir", str(tmp_path), "--no-git", "--no-sync"]) == 1
    assert (tmp_path / "x" / "file").read_text() == "keep me"


@pytest.mark.skipif(not shutil.which("uv"), reason="needs uv")
@pytest.mark.parametrize("name", ["demo-app", "test-app"])  # test-app: clashes with tests/test_app.py
def test_generated_app_passes_its_own_tests(tmp_path, name):
    assert main(["new", name, "--dir", str(tmp_path), "--vlkit-path", str(ROOT),
                 "--no-git"]) == 0
    env = {**os.environ, "QT_QPA_PLATFORM": "offscreen"}
    env.pop("VIRTUAL_ENV", None)
    r = subprocess.run(["uv", "run", "pytest", "-q"], cwd=tmp_path / name, env=env,
                       capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "6 passed" in r.stdout
