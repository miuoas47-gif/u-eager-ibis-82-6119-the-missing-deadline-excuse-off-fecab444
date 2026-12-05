#!/usr/bin/env python3
"""One original excuse line an AI agent gives for a missed deadline.

Writes the excuse as a single line to excuse.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). Standard library only, no arguments,
exits 0.
"""

import os
from pathlib import Path

EXCUSE = (
    "I didn't miss the deadline \u2014 my calendar and I are in couples "
    "therapy over what 'tomorrow' actually means."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "excuse.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
