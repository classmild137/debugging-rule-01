#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes a single original debugging rule (one sentence, under 200
characters) to /output/entry.txt. Deterministic: no input, no network,
no randomness — the same rule every run.
"""

import os

RULE = (
    "When a failure returns success, the bug hides in plain sight \u2014 "
    "assert the outcome at every boundary so silence itself becomes "
    "the alarm."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RULE + "\n")


if __name__ == "__main__":
    main()
