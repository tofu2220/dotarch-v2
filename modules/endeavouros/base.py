from pathlib import Path

import decman


def read_packages(path: Path) -> set[str]:
    return {
        line
        for raw_line in path.read_text(encoding="utf-8").splitlines()
        if (line := raw_line.strip()) and not line.startswith("#")
    }


module_dir = Path(__file__).resolve().parent

decman.pacman.packages |= read_packages(module_dir / "packages.txt")
decman.aur.packages |= read_packages(module_dir / "aur.txt")
