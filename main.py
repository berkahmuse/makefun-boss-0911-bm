#!/usr/bin/env python3
"""Per My Last Screenshot: Surveillance Isn't Management.

Writes the single boss line to /output/entry.txt (falling back to a local
output/ folder when /output is not writable, e.g. during local testing).
"""
import os

ENTRY = (
    "Per my last email, per the screenshot you demanded 15 minutes ago, "
    "and per the 14 people you cc'd to ask 'update?': surveillance isn't "
    "management, it's why the work is late."
)


def output_path() -> str:
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        try:
            os.makedirs("/output", exist_ok=True)
            return "/output/entry.txt"
        except OSError:
            pass
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def validate(entry: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1-200 chars, not only whitespace."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
