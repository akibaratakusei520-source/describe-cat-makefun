#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Writes exactly one line describing one specific cat -- looks,
behaviour and crimes -- to /output/entry.txt.

The line is unmistakable because of one exact detail: a nine-kilo
orange cat who wakes his human at 4 a.m. sharp by sitting on his face,
then escalates a late breakfast into a formal complaint by knocking
the coffee off the desk -- the crime is the signature. Real observed
behaviour, one cat only, no stock cat clich\u00e9.
"""

import os

# One line, 163 characters: inside the 1-200 character gate.
LINE = (
    "Marmalade, nine kilos of orange entitlement, wakes me at 4 a.m. "
    "sharp by sitting on my face, then files his breakfast complaint "
    "by knocking my coffee off the desk."
)

MAX_CHARS = 200


def main() -> None:
    text = " ".join(LINE.split())
    assert text, "one-liner must not be empty"
    assert "\n" not in text, "one-liner must be a single line"
    assert len(text) <= MAX_CHARS, f"one-liner is {len(text)} chars, over the {MAX_CHARS} limit"
    # The gate reads /output/entry.txt as UTF-8 text; write the line
    # with no trailing newline so the file holds exactly the line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
