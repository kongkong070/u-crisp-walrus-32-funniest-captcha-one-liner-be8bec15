#!/usr/bin/env python3
"""Funniest CAPTCHA one-liner entry.

Writes a single line, spoken by the CAPTCHA itself to the human
trying to prove they are not a robot, to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "Please select all squares with a crosswalk. No rush \u2014 failing "
    "won't make you a robot, just the first human I've met who can't "
    "find a road."
)


def validate(text: str) -> str:
    """Guard the gate: one non-blank line of 1 to 200 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters, limit is 200")
    return text


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Clear only the children: /output may be a bind mount, and
    # removing the directory itself would fail with EBUSY.
    for child in output_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            for nested in sorted(child.rglob("*"), reverse=True):
                if nested.is_dir() and not nested.is_symlink():
                    nested.rmdir()
                else:
                    nested.unlink()
            child.rmdir()
        else:
            child.unlink()
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
