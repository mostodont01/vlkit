# __TITLE__

__DESCRIPTION__

PySide6 + QML app in VL's style ([vlkit](https://github.com/mostodont01/vlkit)), with a CLI for everything the app does.

```bash
uv sync
uv run __NAME__ app               # the desktop app
uv run __NAME__ list              # the same data from the terminal
uv run __NAME__ add "Something"
uv run __NAME__ install-desktop   # add it to the app menu
uv run pytest                     # tests (Qt runs headless)
```

Data lives in `~/.local/share/__NAME__` (or `$__ENV___HOME`).

## Layout

- `src/__PKG__/core.py`: the logic, no Qt. Test it first.
- `src/__PKG__/cli.py`: the CLI on top of the logic.
- `src/__PKG__/app/`: the desktop app: `backend.py` (Python ↔ QML), `qml/Main.qml`.

## License

MIT
