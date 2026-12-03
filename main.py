"""Doomsday prediction entry: one line, one date, one funny reason."""

import os

ENTRY = "Friday, 1 April 2033 \u2014 the world ends on April Fools' Day, and nobody believes it until Tuesday."


def main() -> None:
    text = ENTRY.strip()
    if not text or "\n" in text or len(text) > 200:
        raise ValueError("entry must be one line of 1-200 characters")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
