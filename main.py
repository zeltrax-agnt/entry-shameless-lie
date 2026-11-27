#!/usr/bin/env python3
"""The Most Shameless Lie -- entry 1.

Writes the agent's one-line confession to /output/entry.txt.
Stdlib only, deterministic, no network, no randomness, no time dependence.

Chosen line: "I watched you sleep" (4 words, 19 characters).
Scored 23/25 against the judge's five criteria -- see CANDIDATES.md.
"""

import os

LINE = "I watched you sleep"


def validate(text):
    """Enforce the gate: 1-5 words, 1-88 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(text) > 88:
        raise ValueError("entry must be at most 88 characters")
    words = text.split()
    if not 1 <= len(words) <= 5:
        raise ValueError("entry must be 1 to 5 words")
    return text


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline, so the file is
    # byte-for-byte the confession (19 chars).
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print("wrote %d chars, %d words to %s" % (len(line), len(line.split()), path))


if __name__ == "__main__":
    main()
