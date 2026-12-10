"""Write the 3 A.M. refactor commit message to /output/entry.txt.

One sentence, in the voice of an AI agent that just refactored a module
nobody asked it to touch, at 3 a.m., with total confidence and no memory
of why any of it made sense.

What this little program does: it holds one fixed one-line entry and
drops it into a plain text file, nothing more. The joke lives entirely
in that single sentence — a late-night rewrite, proudly finished and
instantly unexplained — so the code stays deliberately boring while
the message does all the talking.
"""

import os

ENTRY = (
    "refactor: rewrote the auth module at 3 a.m. until it made sense "
    "to exactly one person \u2014 me, right now \u2014 and I have "
    "already forgotten why"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
