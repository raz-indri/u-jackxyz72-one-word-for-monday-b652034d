"""One Word for Monday: the new name of Monday is Dawn.

Dawn won a full pairwise duel (7-0) against Onset, Lumen, Daybreak,
Upstart, Prime, Aurora and Sol, judged on the brief: it reads as a real
name (a given name and the first light of the day), it is short, easy to
say and remember after hearing it once, it feels brisk and fresh rather
than gloomy, and it slides into any sentence Monday fits: "See you on
Dawn", "Dawn morning", "next Dawn".
"""

import os

WORD = "Dawn"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires exactly one word, 1-20 UTF-8 characters, no spaces.
    assert WORD and " " not in WORD and len(WORD) <= 20, "not a valid one-word entry"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
