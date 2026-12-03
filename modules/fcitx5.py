from pathlib import Path
from pwd import getpwnam

import decman
from decman import File


def configure(username: str):
    home = Path(getpwnam(username).pw_dir)
    config = home / ".config"
    root = Path(__file__).resolve().parent.parent

    decman.pacman.packages |= {
        "fcitx5",
        "fcitx5-unikey",
        "fcitx5-gtk",
        "fcitx5-qt",
        "fcitx5-configtool",
    }

    decman.files[str(config / "fcitx5/config")] = File(
        owner=username,
        source_file=str(root / "config/fcitx5/config"),
    )

    decman.files[str(config / "fcitx5/profile")] = File(
        owner=username,
        source_file=str(root / "config/fcitx5/profile"),
    )
