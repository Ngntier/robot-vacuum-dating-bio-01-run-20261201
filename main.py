"""Robot vacuum dating bio — make.fun one-liner entry.

Writes a single-line dating-app bio, in the vacuum's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The bio is a string literal below: first person, machine voice, with the
joke's turn landing at the end — the sock it ate, the flat it has mapped,
and the one thing it never does: leave.
"""

import os

LINE = (
    "My ex left because I ate her favourite sock. I'm working on it, "
    "but I know every corner of your flat, and unlike her, "
    "I always come home."
)


def main() -> None:
    # Gate: the bounty requires exactly one line of 1-160 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160, "line fails gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
