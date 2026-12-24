#!/usr/bin/env python3
"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late, I followed a guy with a lanyard into the wrong office "
    "and got handed a laptop."
)


def check_line(line: str) -> str:
    """Keep the excuse inside the gate: one line, 1-140 characters."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if len(cleaned) > 140:
        raise ValueError("entry line is longer than 140 characters")
    return cleaned


def main() -> None:
    line = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
