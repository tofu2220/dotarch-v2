import decman

from lib.files import user_config

decman.pacman.packages |= {
    "git",
    "github-cli",
    "gitleaks",
}

user_config(
    ".config/git/config",
    "config/git/config",
)
