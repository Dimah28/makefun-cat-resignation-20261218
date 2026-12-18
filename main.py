"""Write the cat's one-line resignation letter to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: a one-line resignation letter, at most 25
# words, from a house cat quitting living with its human; the
# sharpest surprising joke with a deadpan sting; relatability from
# real cat frictions like feeding times; originality over stock nap
# and box jokes; a formal resignation register played straight while
# sounding like a cat wrote it. Four minutes late with breakfast is
# the unforgivable breach, and the notice period ends at a sunbeam.
# 131 characters, 23 words.
ENTRY = (
    "Dear management, after six years of unpaid night shifts and "
    "being fed at 6:04 instead of 6:00, I resign effective the "
    "next sunbeam."
)


def main():
    # Gate: UTF-8 text of 1 to 200 characters, at most 25 words.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert len(ENTRY.split()) <= 25
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
