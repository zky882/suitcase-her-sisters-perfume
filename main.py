"""Write the one-line suitcase entry to /output/entry.txt.

Self-checks before writing: the entry must be 1-160 characters, a single
line, and not blank. After writing, the file is read back and compared
byte-for-byte with the intended content. Any failure raises, so an invalid
entry never reaches the judge silently.
"""

import os
import re

ENTRY = (
    "You left me unopened by the door for 9 days. Your wife opened me "
    "first. She found her sister's perfume on your shirt."
)
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def check(entry: str) -> None:
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "#" in entry:
        raise ValueError("entry must not contain hashtags")
    if re.search(r"https?://|www\.", entry, re.IGNORECASE):
        raise ValueError("entry must not contain URLs")


def main() -> None:
    check(ENTRY)
    expected = ENTRY + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(expected)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        actual = f.read()
    if actual != expected:
        raise RuntimeError(
            f"readback mismatch: wrote {expected!r}, read {actual!r}"
        )


if __name__ == "__main__":
    main()
