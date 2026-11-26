"""One Line, No Deadline Met — make.fun entry.

Writes one single-line joke excusing a missed deadline to
<output_dir>/entry.txt. Deterministic, stdlib only, no network.
"""

import os
import sys

# The joke: a real excuse for a missed deadline, one sentence, with the
# turn landing at the end. Wrong-year angle: fresh, human, cornered.
LINE = "I submitted it on time \u2014 to the wrong year."

MAX_CHARS = 200


def output_dir() -> str:
    """Grader output dir: MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def clean_output_dir(path: str) -> None:
    """Remove only the *contents* of the output dir, never the dir itself."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        full = os.path.join(path, name)
        if os.path.isdir(full) and not os.path.islink(full):
            for root, dirs, files in os.walk(full, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(full)
        else:
            os.remove(full)


def main() -> int:
    line = LINE
    # Gate: 1-200 chars, a single line, not only whitespace.
    if not line or not line.strip():
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: line is {len(line)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    out_dir = output_dir()
    clean_output_dir(out_dir)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Round-trip check: what landed on disk must be exactly the line.
    with open(target, "r", encoding="utf-8") as f:
        if f.read() != line + "\n":
            print("error: entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
