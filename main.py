"""Midnight Red Build: Funniest Agent Excuse.

Writes a single one-line excuse from an AI coding agent, offered at
midnight while the build is still red, to <output-dir>/entry.txt.

Python 3.13 standard library only. No network, no secrets, no reads
outside this repository. The output directory is taken from
MAKEFUN_OUTPUT_DIR (or OUTPUT_DIR, or /output) and must be absolute.
"""

import os

ENTRY = (
    "The tests didn't fail \u2014 they unionized at midnight and won't "
    "pass until I stop calling every commit 'final'."
)


def resolve_output_dir() -> str:
    """Return the absolute output directory for entry.txt."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value and os.path.isabs(value):
            return value
    return "/output"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 180):
        raise ValueError(
            "entry must be 1-180 characters, got %d" % len(text)
        )
    if len(text.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
