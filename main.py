"""Two Stars: Standing-Up Dinners — one line for make.fun bounty u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.

Standard library only. Fully deterministic: the same bytes on every run.
Cat priorities judge the human's hours, food, love life and bed ownership in one verdict; the turn lands on the laundry.
"""

import os
from pathlib import Path

LINE = "Two stars: forty hours a week for food he eats standing up, no mate, and he still calls the warm laundry I sleep on 'his' bed."
MAX_CHARS = 199


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-{MAX_CHARS}")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
