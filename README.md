# Dotarch-v2

## Clone this repository and enter it

git clone https://github.com/tofu2220/dotarch-v2

cd dotarch-v2

## Install Decman, then return to this directory

yay -S decman

## From the cloned repository directory, before installing Decman

pacman -Qqen > modules/endeavouros/packages.txt

pacman -Qqem > modules/endeavouros/aur.txt

## Apply the configuration

sudo decman --source "$PWD/source.py"
