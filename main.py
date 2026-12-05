#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off -- make.fun entry.

Writes one original, funny, one-line excuse for a missing deadline to
``excuse.txt`` in the output directory (``MAKEFUN_OUTPUT_DIR``, the
grader's ``/output``) and prints it to stdout.

Deterministic by design: the excuse is a fixed string, there is no
randomness, no clock, no network and no input. Every run writes the
exact same bytes.
"""

import os
import sys

EXCUSE = (
    "I didn't miss the deadline -- my calendar and I are in couples "
    "therapy over what 'tomorrow' actually means."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "excuse.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    # The grader reads /output as another user: leave it world-readable.
    os.chmod(path, 0o644)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
