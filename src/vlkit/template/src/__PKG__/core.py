"""The logic, no Qt: a list of items saved as JSON. Replace it with the real thing."""

import json
import os
from pathlib import Path


def data_dir() -> Path:
    env = os.environ.get("__ENV___HOME")
    if env:
        return Path(env)
    base = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
    return base / "__NAME__"


class Items:
    """Items in <data dir>/items.json, written on every change."""

    def __init__(self, folder: Path | None = None):
        self.path = (folder or data_dir()) / "items.json"
        self._items: list[str] = (json.loads(self.path.read_text("utf-8"))
                                  if self.path.is_file() else [])

    def all(self) -> list[str]:
        return list(self._items)

    def add(self, text: str) -> str:
        text = text.strip()
        if not text:
            raise ValueError("empty item")
        self._items.append(text)
        self._save()
        return text

    def remove(self, index: int) -> str:
        if not 0 <= index < len(self._items):
            raise IndexError(f"no item {index + 1}")
        item = self._items.pop(index)
        self._save()
        return item

    def _save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self._items, ensure_ascii=False, indent=1), "utf-8")
        tmp.replace(self.path)
