#!/usr/bin/env python3
"""Write the R1 warning-label entry to /output/entry.txt (or argv[1] / ENTRY_OUTPUT)."""
import os
import sys

# R1 revision after round 2 (rank 4/6, outside the 3 paid places): "fingers"
# names the specific, instantly recognised superglue risk instead of the
# abstract "skin", and "everything else" sharpens the deadpan contrast —
# the one thing this adhesive bonds instantly is the user's fingers.
LABEL = "WARNING: Bonds fingers instantly; everything else, eventually."


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
