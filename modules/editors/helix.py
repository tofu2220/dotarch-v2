import os
import pwd
from pathlib import Path

import decman

user = os.environ.get("SUDO_USER") or os.environ["USER"]
home = Path(pwd.getpwnam(user).pw_dir)
root = Path(__file__).resolve().parents[2]

decman.pacman.packages |= {
    "helix",
}

decman.files[str(home / ".config/helix/config.toml")] = decman.File(
    source_file=str(root / "config/helix/config.toml"),
    owner=user,
    permissions=0o644,
)
