#!/usr/bin/env python3
"""One-line excuse for being late.

The joke is in the small, honest scene: someone who was actually
ready, sat down for ten seconds to put their socks on, and lost
twenty minutes to the bed. No traffic, no villain, just a person
betrayed by furniture they own.
"""

import os
from pathlib import Path

LINE = (
    "Sorry — I only sat on the bed to put my socks on, then woke up "
    "20 minutes later still holding one."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
