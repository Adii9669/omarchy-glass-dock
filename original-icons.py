import json
import os
from pathlib import Path

# Prefer application artwork from hicolor, ahead of generated theme overrides.
data_dirs = [os.getenv("XDG_DATA_HOME") or Path.home() / ".local/share",
             *(os.getenv("XDG_DATA_DIRS") or "/usr/local/share:/usr/share").split(":")]
theme_icons = Path.home() / ".local/state/omarchy/current/icons"
icons = {}
for data_dir in filter(None, data_dirs):
    base = Path(data_dir) / "icons/hicolor"
    for size in ("scalable", "256x256", "128x128", "512x512", "96x96", "64x64",
                 "48x48", "32x32", "24x24", "16x16"):
        for path in (base / size / "apps").glob("*"):
            if path.suffix.lower() in (".svg", ".png", ".xpm") and path.is_file():
                if path.is_symlink() and path.resolve().is_relative_to(theme_icons):
                    continue
                icons.setdefault(path.stem, path.as_uri())
for path in Path("/usr/share/pixmaps").glob("*"):
    if path.suffix.lower() in (".svg", ".png", ".xpm") and path.is_file():
        icons.setdefault(path.stem, path.as_uri())
print(json.dumps(icons))
