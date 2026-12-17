"""Midnight Pillow Confession.

One short funny line: the 12 a.m. text from the thing you sleep on.
The program writes exactly that line, and nothing else, to the entry
file the grader reads. It is deterministic, offline, and instant.
"""

import os

# The pillow has supported this head for years and has finally decided
# to say something about how little credit it gets for the arrangement.
LINE = (
    "I support your head eight hours a night, and you still tell "
    "people you sleep alone."
)


def entry_path():
    """Where the graded line goes, overridable only for local checks."""
    return os.environ.get("ENTRY_PATH", "/output/entry.txt")


def check(line):
    """Refuse to ship anything the gate would refuse: 1-140 chars,
    real text, and a closing period for the punchline snap."""
    if not 1 <= len(line) <= 140:
        raise ValueError("line outside the 1-140 character gate")
    if not line.strip() or not line.endswith("."):
        raise ValueError("line must be text ending with a period")
    return line


def main():
    path = entry_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the closing period is the last byte, so the
    # punchline lands with the snap the format asks for.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(check(LINE))


if __name__ == "__main__":
    main()
