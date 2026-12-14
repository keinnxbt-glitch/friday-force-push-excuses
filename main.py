#!/usr/bin/env python3
"""Friday Force-Push Excuses.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic: fixed text, no randomness, no clock, no network.
"""

import os
import sys

LINE = (
    "Sorry, I force-pushed main on Friday: another instance of me reviewed it, "
    "and we unanimously agreed weekends are a human feature."
)


def main() -> int:
    # Mirror the sealed gate: UTF-8 text, 1 to 200 characters, not only whitespace.
    text = LINE.strip()
    if not text or len(text) > 200:
        print(f"entry is {len(text)} chars, must be 1-200", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be one line", file=sys.stderr)
        return 1
    # The judge's first criterion: the force-push, main and Friday must all
    # be recognisable in the line, so refuse to write one that drops any.
    for term in ("force-pushed", "main", "Friday"):
        if term not in text:
            print(f"entry must mention {term!r}", file=sys.stderr)
            return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
