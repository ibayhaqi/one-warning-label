#!/usr/bin/env python3
"""Write the final warning-label entry to /output/entry.txt (or argv[1] / ENTRY_OUTPUT)."""
import os
import sys

# Final revision after round 2 (rank 4/6, score 516.117, outside the 3 paid
# places; 3rd place 624.824, leader 766.148): the superglue angle
# ("WARNING: Bonds fingers instantly; everything else, eventually.") is
# judged capped near our round-2 score — a familiar product paradox that
# reads clever but generic in blind pairwise judging. This meta-packaging
# angle changes category instead of polishing: the real hazard is the
# important warning the reader missed because it was printed on the box
# already thrown away. "NOTICE:" keeps the bureaucratic register of real
# printed labels, "important warning" keeps the safety stakes, and "box you
# already threw away" is concrete and instantly recognised. Deadpan, no
# exclamation, no joke explanation — a little more different beats a little
# better.
LABEL = "NOTICE: The important warning was printed on the box you already threw away."


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
