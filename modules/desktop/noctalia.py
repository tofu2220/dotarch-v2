import os
import pwd
from pathlib import Path

import decman

user = os.environ.get("SUDO_USER") or os.environ["USER"]
home = Path(pwd.getpwnam(user).pw_dir)
root = Path(__file__).resolve().parents[2]

decman.pacman.packages |= {
    "noctalia",
}

decman.systemd.enabled_units |= {"bluetooth.service"}

decman.files[str(home / ".config/noctalia/dotarch.toml")] = decman.File(
    source_file=str(root / "config/noctalia/dotarch.toml"),
    owner=user,
    permissions=0o644,
)
