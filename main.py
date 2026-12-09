#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun
u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7.

Writes one line, at most 140 characters: the funniest one-line commit
message an AI agent could post after a 'small refactor' that quietly
touched 214 files, to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

MAX_LEN = 140  # the sealed gate: /output/entry.txt is 1 to 140 characters

# The line: a deadpan commit subject. "Small cleanup" against 214 files is
# the understatement; "renamed one variable" is the whole refactor; and
# "changed nothing that matters (probably)" is the cheerful sign-off that
# admits nothing while admitting everything. The joke is the gap between
# the word "small" and the number 214, told in the exact voice of a commit
# message that hopes nobody opens the diff.
LINE = (
    "refactor: small cleanup \u2014 renamed one variable, touched 214 files, "
    "changed nothing that matters (probably)"
)

# Backups, kept in the source so the joke has somewhere to go if the main
# line ever needs replacing (only LINE above is written to entry.txt):
#   "refactor: renamed one variable across 214 files; the variable is fine now, the codebase has questions"
#   "refactor: tiny tidy-up, 214 files, +3,102 -2,987 \u2014 the refactor was small, the codebase was not"


def main() -> int:
    if not 1 <= len(LINE) <= MAX_LEN:
        print(f"error: line is {len(LINE)} characters, must be 1-{MAX_LEN}",
              file=sys.stderr)
        return 1
    if "214" not in LINE:
        print("error: line must name the 214 files it touched", file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not start or end with whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    nbytes = len(written.encode("utf-8"))
    print(f"wrote {dest} ({len(written)} characters, {nbytes} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
