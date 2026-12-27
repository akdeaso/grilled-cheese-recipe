#!/usr/bin/env python3
"""One-line recipe for the perfect grilled cheese sandwich.

Writes the single sentence to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "Kewpie mayo edge-to-edge outside thick sourdough, grated sharp "
    "cheddar, Gruyère, Dijon inside; lid on low 3 minutes, press, flip "
    "uncovered 2 for shattering crust, lava center; dunk in tomato soup."
)


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE, "line must be a single line"
    assert all(ord(ch) >= 32 for ch in LINE), "no control characters"
    assert LINE.endswith("."), "one clean sentence"
    assert 1 <= len(LINE) <= 200, "line must fit the 1-200 character gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
