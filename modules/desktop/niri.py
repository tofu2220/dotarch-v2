import os
import pwd
from pathlib import Path

import decman

user = os.environ.get("SUDO_USER") or os.environ["USER"]
home = Path(pwd.getpwnam(user).pw_dir)
root = Path(__file__).resolve().parents[2]

decman.pacman.packages |= {
    "niri",
    "xwayland-satellite",
    "xdg-desktop-portal-gnome",
    "xdg-desktop-portal-gtk",
    "alacritty",
}

for config_file in (root / "config/niri").glob("*.kdl"):
    decman.files[str(home / ".config/niri" / config_file.name)] = decman.File(
        source_file=str(config_file),
        owner=user,
        permissions=0o644,
    )
