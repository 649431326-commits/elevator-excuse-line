#!/usr/bin/env python3
"""Write a one-line elevator excuse to /output/entry.txt."""

import os

LINE = (
    "I'm not broken; I stopped between 6 and 7 because the guy in the wet "
    "socks was about to press 8, and I refuse to be his personal sauna again."
)


def validate(line: str) -> str:
    """Return the stripped line, enforcing the one-liner rules."""
    stripped = line.strip()
    if stripped != line:
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if not 1 <= len(stripped) <= 160:
        raise ValueError(f"entry must be 1..160 characters, got {len(stripped)}")
    return stripped


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
