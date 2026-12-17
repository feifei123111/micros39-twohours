"""Two Hours Late, One Perfect Excuse -- entry builder.

Candidate texts weighed before choosing (limit: 25 words, gate 180 chars):
  1. Alarm trial-separation gag -- cute, but the boss may not feel the panic.
  2. Five alarms slept through like a group project -- relatable, visual,
     and it admits fault instead of inventing a traffic epic.
  3. Phone updated itself overnight -- believable, sadly worn smooth by use.
  4. Neighbour's rooster retired -- fresh image, yet it dodges oversleeping.
  5. Dreamt I was already at work -- charming, though a stock dream joke.
  6. Cat sat on the snooze button -- warm, but cats carry too many entries.
Pick: candidate 2, tightened so the two-hour lateness is stated outright.
"""

import os

TEXT = (
    "Boss, I set five alarms for work and slept through all five like a "
    "group project; I'm up now, two hours late, sprinting in."
)


def check(text: str) -> None:
    # Gate: one line, 1..180 chars; brief: at most 25 words to the boss.
    assert "\n" not in text
    assert 1 <= len(text) <= 180, len(text)
    assert len(text.split()) <= 25, len(text.split())
    assert "two hours late" in text


def main() -> None:
    check(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
