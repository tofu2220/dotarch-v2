import os
import pwd
from pathlib import Path

import decman

user = os.environ.get("SUDO_USER") or os.environ["USER"]
home = Path(pwd.getpwnam(user).pw_dir)
root = Path(__file__).resolve().parents[2]

decman.pacman.packages |= {
    "fish",
    "starship",
}

decman.files[str(home / ".config/fish/config.fish")] = decman.File(
    source_file=str(root / "config/fish/config.fish"),
    owner=user,
    permissions=0o644,
)

# To make fish default, run: chsh -s "$(command -v fish)"
