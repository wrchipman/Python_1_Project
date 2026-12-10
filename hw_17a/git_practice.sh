#!/bin/sh
# Lesson 17, Part 1. Run from an empty folder.
set -x
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
mkdir garden_log
cd garden_log
printf 'Basil on the windowsill\nTomatoes by the fence\nMint in its own pot\n' > garden.txt
printf 'print("Water the basil")\nprint("Water the tomatoes")\n' > watering.py
git init
git add garden.txt watering.py
git commit -m "Add garden notes and watering reminder"
echo 'Chives near the door' >> garden.txt
echo 'print("Water the mint")' >> watering.py
git status
git diff
git add watering.py
git commit -m "Add mint to the watering reminder"
git add garden.txt
git commit -m "Add chives to the garden notes"
sed -i '2d' watering.py
git diff
git restore watering.py
cat watering.py
git log --oneline
git status
