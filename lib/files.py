import os
import pwd
from pathlib import Path

import decman

ROOT = Path(__file__).resolve().parent.parent
USER = os.environ.get("SUDO_USER") or os.environ["USER"]
HOME = Path(pwd.getpwnam(USER).pw_dir)


def user_config(destination: str, source: str) -> None:
    decman.files[str(HOME / destination)] = decman.File(
        source_file=str(ROOT / source),
        owner=USER,
        permissions=0o644,
    )
