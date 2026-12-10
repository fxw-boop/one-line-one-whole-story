#!/usr/bin/env python3
"""One Line, One Whole Story -- make.fun entry.

The program writes one line to /output/entry.txt: a complete tiny story
with a character, a turn, and an ending that lands.

The line: Edna has set two plates every morning for forty years -- one for
herself, one for someone who is gone now. This morning she sets one plate,
eats slowly, and for the first time tastes her own cooking. The turn is the
second plate disappearing; the ending reframes the whole forty years: she
spent them cooking for someone else.
"""

import os

LINE = (
    "Every morning for forty years, Edna set two plates; this morning "
    "she set one, ate slowly, and finally tasted her own cooking."
)

# The bounty gates the entry at 1-240 characters, one line, UTF-8 text.
MAX_CHARS = 240


def validate(line):
    """Fail loudly instead of silently writing an entry the grader rejects.

    Guards the bounty gate (1-240 characters, single line) so a future edit
    to LINE can never produce an invalid artifact by accident.
    """
    if not line or line.strip() != line:
        raise ValueError("entry line must be non-empty text, not only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")


def output_path():
    """Where the graded artifact goes.

    The harness runs the entry with /output mounted; a local run may point
    MAKEFUN_OUTPUT_DIR somewhere else instead.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # No trailing newline: the file holds exactly the one line.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back and prove the artifact is exactly the line we validated:
    # a partial write or an encoding slip must fail here, never reach the gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the validated line")
    # The grader reads the artifact as another user: keep it world-readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
