#!/usr/bin/env python3
"""Toddler's One-Line Negotiation entry.

Writes one funny toddler negotiation line to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import sys

LINE = (
    "You read me one, now I read you one, "
    "and mine will take ages because I can't read yet."
)


def candidate_dirs():
    """Yield output directories to try, best first."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield os.path.join(os.getcwd(), "output")


def write_entry():
    """Write LINE to entry.txt, falling back if /output is unwritable."""
    last_error = None
    seen = set()
    for directory in candidate_dirs():
        if directory in seen:
            continue
        seen.add(directory)
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE)
            os.chmod(path, 0o644)
            return path
        except OSError as exc:  # unwritable target: try the next one
            last_error = exc
            continue
    raise last_error


def main():
    path = write_entry()
    print(LINE)
    print(f"wrote {len(LINE)} characters to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
