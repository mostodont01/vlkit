# __TITLE__

Made from the vlkit template (github.com/mostodont01/vlkit).

- Logic in `src/__PKG__/core.py` (no Qt), CLI in `cli.py`, UI in `app/` (backend.py + qml/). New features: logic + CLI first, then the UI.
- UI uses `import VLKit` (Theme, VWindow, VButton, VTextField, VPanel, VLabel, Toast). Colours and sizes come from `Theme`, never hard-coded hex. Missing a component? Add it to vlkit, not here.
- Tests: `uv run pytest` (headless Qt via QT_QPA_PLATFORM=offscreen). Every feature and fix gets a test.
