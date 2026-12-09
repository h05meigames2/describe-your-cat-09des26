# SPDX-License-Identifier: MIT
"""Describe Your Cat in One Line — entry program.

Writes one specific line about Milo, a one-eyed ginger tom, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "Milo, my one-eyed ginger tom, wakes me at 4:07 sharp by dropping "
    "the basil plant he murdered on my face, then steals my chair the "
    "second I stand up."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
