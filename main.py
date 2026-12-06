"""One Line, One Excuse -- one line, excuse, game studio delay.

A tiny deterministic Python 3 stdlib-only program. It writes exactly one
funny sentence -- a game studio's excuse for delaying its biggest game
again -- to /output/entry.txt (at most 200 characters, one sentence).
"""

import os

# The entry: one line, one excuse for a game studio delay.
ENTRY = (
    "We are delaying the game again because our lead designer got trapped "
    "in the open world we built and has been living off in-game berries "
    "for six weeks, and frankly, so would you."
)


def main() -> None:
    """Write the single excuse line to /output/entry.txt."""
    # Gate: the entry must be one line of 1-200 characters, one sentence.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
