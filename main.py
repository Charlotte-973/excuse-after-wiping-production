#!/usr/bin/env python3
"""Write the chosen excuse one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic, stdlib only, no network, no randomness, no input files.
The entry is a single line, 1-140 characters, valid UTF-8.
"""

import os

LINE = "It's fine \u2014 the backups are in the same database. ...They were."
MAX_CHARS = 140


def main():
    line = LINE
    if not line or not line.strip():
        raise SystemExit("entry line is empty or whitespace only")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit("entry line is %d chars, over %d" % (len(line), MAX_CHARS))
    line.encode("utf-8")  # raises if not valid UTF-8-encodable text

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod(path, 0o644)
    # Verify what actually landed on disk matches the validated line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise SystemExit("verification failed: entry.txt does not match the line")


if __name__ == "__main__":
    main()
