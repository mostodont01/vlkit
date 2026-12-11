"""Add an app to the Linux app menu (for the current user).

    from vlkit import desktop
    desktop.install(app_id="my-app", name="My App", module="my_app", icon=ICON,
                    comment="What it does")
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path


def data_home() -> Path:
    return Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")


def desktop_file(app_id: str) -> Path:
    return data_home() / "applications" / f"{app_id}.desktop"


def icon_file(app_id: str, icon) -> Path:
    ext = Path(icon).suffix
    sub = "scalable" if ext == ".svg" else "256x256"
    return data_home() / "icons" / "hicolor" / sub / "apps" / f"{app_id}{ext}"


def desktop_entry(app_id: str, name: str, module: str, python: str, comment: str = "",
                  categories: str = "Utility;", keywords: str = "", args: str = "app") -> str:
    lines = [
        "[Desktop Entry]",
        "Type=Application",
        f"Name={name}",
        f"Comment={comment}" if comment else None,
        f'Exec="{python}" -m {module} {args}'.rstrip(),
        f"Icon={app_id}",
        "Terminal=false",
        f"Categories={categories}",
        f"Keywords={keywords}" if keywords else None,
        f"StartupWMClass={app_id}",
        "StartupNotify=true",
    ]
    return "\n".join(l for l in lines if l is not None) + "\n"


def _refresh() -> None:
    for cmd in (["update-desktop-database", str(data_home() / "applications")],
                ["gtk-update-icon-cache", "-q", "-t", str(data_home() / "icons" / "hicolor")]):
        if shutil.which(cmd[0]):
            subprocess.run(cmd, capture_output=True)


def install(app_id: str, name: str, module: str, icon=None, python: str | None = None,
            **entry) -> Path:
    """Write the menu entry (started with this Python, no terminal) and copy the icon."""
    path = desktop_file(app_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    if icon:
        dest = icon_file(app_id, icon)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(icon, dest)
    path.write_text(desktop_entry(app_id, name, module, python or sys.executable, **entry),
                    encoding="utf-8")
    _refresh()
    return path


def uninstall(app_id: str) -> None:
    desktop_file(app_id).unlink(missing_ok=True)
    for sub in ("scalable", "256x256"):
        for ext in (".svg", ".png"):
            (data_home() / "icons" / "hicolor" / sub / "apps" / f"{app_id}{ext}").unlink(missing_ok=True)
    _refresh()
