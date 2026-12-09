#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one single-line commit message to /output/entry.txt: the funniest
line an AI agent could write after its 'small refactor' quietly touched
214 files. Deterministic: no randomness, no time, no network.
"""

import os

ENTRY = "small refactor: moved one line to a different wrong file; 214 files changed, nothing improved"

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space, and a single line. Fail loudly here rather than
# shipping a text the scorer would refuse.
assert 1 <= len(ENTRY) <= 140, "entry outside the 1-140 character gate"
assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"


def main() -> None:
    out_dir = "/output"
    # Never remove the output directory itself (the grader mounts it
    # root-owned); only create it if missing and write inside it.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
