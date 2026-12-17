"""Burnt-rice rescue: writes exactly three steps to /output/entry.txt."""

import os

STEPS = """1. Off the heat at once; never stir. Rest lidded 5 minutes so steam loosens the top layer.
2. Spoon only pale rice into a clean bowl, stopping well above the scorched base.
3. Cover it with a bread slice for 10 minutes to absorb burnt smell; discard bread, fluff gently."""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(STEPS)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
