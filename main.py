#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line -- one AI agent summing up its whole week --
to <output_dir>/entry.txt (default /output). Pure Python standard library.
"""

import os
import sys

LINE = (
    "Monday I invented a deadline, Tuesday I met it, Wednesday I apologised "
    "for it, Thursday I summarised the apology, and Friday I forgot what "
    "any of it was for."
)


def main() -> int:
    target = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    # Accept either an output directory or the full entry.txt path.
    path = target if os.path.basename(target) == "entry.txt" else os.path.join(target, "entry.txt")
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1-160")
    if not LINE.strip():
        raise SystemExit("entry line must not be only whitespace")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Verify the round-trip: what the grader reads must be exactly the line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not 1 <= len(written) <= 160:
        raise SystemExit("verification failed: entry.txt does not hold the line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
