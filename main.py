#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt.

Describe Your Cat in One Line (make.fun).
The entry is a single line, at most 200 characters.
"""

import os

ENTRY = (
    "Biscuit has stolen the same red sock twelve times and hides it "
    "behind the fridge, guarding it like buried treasure."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only white space. Fail loudly instead of
    # writing an entry the scorer would refuse.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
