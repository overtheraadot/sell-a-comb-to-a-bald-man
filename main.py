#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes a single sales line (at most 199 characters) to entry.txt.
Pure Python 3 standard library, no network, no reads outside the repo.
"""

import os

ENTRY = (
    "For $49, this hand-finished comb is a luxury scalp massager, "
    "beard styler and back scratcher \u2014 a full head spa, no hair required."
)


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be empty"
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 199, f"entry is {len(line)} chars, must be 1-199"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./out"
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    # Re-read and re-check what was actually written, so a bad write
    # can never silently pass the gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read().strip()
    assert written == line, "written entry does not match the pitch"
    assert 1 <= len(written) <= 199, "written entry fails the 1-199 gate"
    print(f"Wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
