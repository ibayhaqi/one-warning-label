#!/usr/bin/env python3
"""Write the warning-label entry to /output/entry.txt (or argv[1] / ENTRY_OUTPUT)."""
import os
import sys

LABEL = "WARNING: Bonds skin instantly; most objects, eventually."


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
