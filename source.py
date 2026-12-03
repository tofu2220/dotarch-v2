import os

from modules import fcitx5


def load_modules() -> None:
    import importlib
    from pathlib import Path

    modules_dir = Path("modules").resolve()

    for path in sorted(modules_dir.rglob("*.py")):
        if path.name.startswith("_"):
            continue

        relative_path = path.relative_to(modules_dir).with_suffix("")
        module_name = ".".join(("modules", *relative_path.parts))
        _ = importlib.import_module(module_name)


load_modules()

user = os.environ.get("SUDO_USER") or os.environ["USER"]
fcitx5.configure(user)
