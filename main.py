"""Write the suitcase one-liner to /output/entry.txt.

Gate: UTF-8, one line, 1-160 characters, not blank. The written file is
read back and compared byte-for-byte; any failure raises.
"""

import os
import re

ENTRY = (
    "You left me unopened by the door for 9 days. Your wife opened me "
    "first. She found her sister's perfume on your shirt."
)
OUTPUT_PATH = "/output/entry.txt"


def check(entry):
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry or not entry.strip():
        raise ValueError("entry must be one non-blank line")
    if "#" in entry or re.search(r"https?://|www\.", entry, re.I):
        raise ValueError("entry must not contain hashtags or URLs")


def main():
    check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        if f.read() != ENTRY + "\n":
            raise RuntimeError("readback mismatch")


if __name__ == "__main__":
    main()
