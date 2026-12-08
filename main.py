#!/usr/bin/env python3
"""Write one GPS joke line to /output/entry.txt.

The joke keeps the calm, helpful navigation voice: the unit has no
idea which exit is right, so it outsources the decision to the
driver's feelings and promises to redraw the map around whatever
happens next. No recalculating gag, one spoken line, under the
200-character gate.
"""

import os

LINE = (
    "At the next junction, take the exit that feels emotionally "
    "correct, and I will update the map to agree with you."
)


def main():
    # Gate guard: exactly one spoken line, 1 to 200 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry must be 1 to 200 characters"
    assert LINE.endswith("."), "a GPS line should sound finished"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
