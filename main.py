"""Robot vacuum dating bio — make.fun one-liner entry.

Writes a single-line dating-app bio, in the vacuum's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The bio is a string literal below: first person, machine voice. The joke
runs in three beats:

1. Confession — "I ate her favourite sock" sets up a vacuum's classic
   crime and explains why the ex left.
2. Pivot — "I'm working on it" is the half-hearted self-improvement
   nod, then the vacuum brags about what it does best: it knows every
   corner of your flat (mapping, its one real superpower).
3. Turn at the end — "unlike her, I always come home" flips the
   breakup: the machine is the loyal one, and coming home is literally
   what a robot vacuum does (dock, recharge, repeat).

Keeping the punchline last matters: the first two beats read as a
dating profile, the last line reframes the whole thing as a vacuum.
"""

import os

LINE = (
    "My ex left because I ate her favourite sock. I'm working on it, "
    "but I know every corner of your flat, and unlike her, "
    "I always come home."
)


def main() -> None:
    # Bounty gate: exactly one line, 1-160 characters. Fail loudly here
    # rather than shipping a file the grader would reject.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160, "line fails gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Single trailing newline: the file holds the bio line and nothing else.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
