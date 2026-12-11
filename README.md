# vlkit

The shared look and the starting point for my PySide6 + QML apps (VL's dark theme).

- **UI kit:** a QML module, `import VLKit`: `Theme` (colours, sizes), `VWindow` (window + `toast()`), `VButton` (normal / primary / danger / subtle), `VTextField`, `VPanel`, `VLabel`, `Toast`.
- **Python helpers:** `vlkit.run_app(...)` / `vlkit.create_engine(...)` (the import path is set for you), `vlkit.desktop.install(...)` for the app menu.
- **Template:** `vlkit new my-app` makes a ready app: logic / CLI / UI split, a VL-style window, icon, app-menu entry, pytest (headless Qt) and GitHub Actions CI. Its tests pass out of the box.

```bash
uv tool install git+https://github.com/mostodont01/vlkit   # or: uv tool install -e .
vlkit new my-app --title "My App" --description "What it does"
cd my-app && uv run pytest && uv run my-app app
vlkit gallery          # every component in one window
```

Apps depend on it with `vlkit` in `dependencies` and
`[tool.uv.sources] vlkit = { git = "https://github.com/mostodont01/vlkit" }` (the template does this).

## Developing

```bash
uv sync
uv run pytest   # also generates an app and runs its tests
```

## License

MIT
