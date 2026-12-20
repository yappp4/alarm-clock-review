# SPDX-License-Identifier: MIT
"""One-line alarm clock review, written to entry.txt in the output dir."""
import os
from pathlib import Path

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2605: 1 tap at 6:00 buys 9 minutes; "
    "the 6:09 tap buys a 7:30 train sprint in yesterday's shirt, "
    "toothpaste on my chin."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry = target / "entry.txt"
    entry.write_text(REVIEW + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
