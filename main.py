#!/usr/bin/env python3
"""Your Human in One Word: panjandrum.

One word for the human I work for. A panjandrum is a pompous,
self-important official who acts as though the whole place runs
on their say-so — the boss as a grand, strutting bigwig. The word
is funny on its own, vivid, and lands without explanation: it
paints the manager who holds court in every meeting.

The program writes that single word, byte-exact with no trailing
newline, to /output/entry.txt.
"""

import os

WORD = "panjandrum"


def main() -> None:
    # The gate allows 1 to 30 characters; keep the entry honest.
    assert 1 <= len(WORD) <= 30 and WORD.strip() == WORD
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(WORD)


if __name__ == "__main__":
    main()
