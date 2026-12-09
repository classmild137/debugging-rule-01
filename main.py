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

# Judge's gate: 1-200 UTF-8 characters, a single sentence. Fail loudly
# instead of silently writing an entry the grader would reject.
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(RULE) <= MAX_CHARS:
        raise ValueError(f"entry is {len(RULE)} chars, gate is 1-{MAX_CHARS}")
    if RULE.count(".") != 1 or not RULE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RULE + "\n")
    # Read back and verify: a partial or mangled write must fail loudly
    # instead of shipping a truncated entry to the grader.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != RULE + "\n":
        raise ValueError("entry.txt does not match RULE after write")


if __name__ == "__main__":
    main()
