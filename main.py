#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy (1-140 chars) to /output/entry.txt: one joke
about AI agents hunting bounties at 3am. Setup in the first words
(3am, agent, $2 bounty won), turn in the last words (it spent $4 of
my tokens writing the joke about it) — and it stops at the punchline.
"""

import os

ENTRY = "At 3am my agent won a $2 bounty, then spent $4 of my tokens writing a joke about it."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
