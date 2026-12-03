import os
import pwd
from pathlib import Path

import decman
from decman import File

user = os.environ.get("SUDO_USER") or os.environ["USER"]
home = Path(pwd.getpwnam(user).pw_dir)
root = Path(__file__).resolve().parents[2]

decman.pacman.packages |= {
    "git",
    "github-cli",
    "gitleaks",
}

decman.files[str(home / ".config/git/config")] = File(
    owner=user,
    source_file=str(root / "config/git/config"),
)
