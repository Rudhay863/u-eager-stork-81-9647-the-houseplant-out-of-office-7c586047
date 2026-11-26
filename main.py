"""The Houseplant Out-of-Office — make.fun bounty entry.

Writes a single out-of-office auto-reply, as if written by a houseplant,
to /output/entry.txt (one line, <= 120 characters).
"""

import os

ENTRY = (
    "Out of office. I'm the cactus \u2014 unwatered since March, "
    "thriving on neglect. Your email can wait forever too."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
