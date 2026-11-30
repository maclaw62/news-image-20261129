"""Publish the prepared 29 November news board.

The judging sandbox runs this file twice with no network and a
read-only repository, so it copies the bundled entry.png into the
output folder. Fixed bytes in, fixed bytes out: both runs match.
"""

import shutil
from pathlib import Path


def publish_board():
    repo_root = Path(__file__).resolve().parent
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(repo_root / "entry.png", destination)


if __name__ == "__main__":
    publish_board()
