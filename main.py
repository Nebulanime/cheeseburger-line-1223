"""One-line cheeseburger recipe entry.

Deterministic, stdlib-only: writes the exact entry text to
/output/entry.txt with no trailing newline.
"""

import os

# Final entry (158 characters, single line, limit 160).
ENTRY = "Toast a plain bun; griddle a 45g beef patty with salt and pepper, melt American cheese, add ketchup, mustard, soaked minced onion and a pickle; wrap 1 minute."

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Ensure the entry is non-empty, single-line, and within limit."""
    if not entry:
        raise ValueError("entry must be non-empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 160:
        raise ValueError("entry must be at most 160 characters")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
