"""Write a four-line original game pitch to entry.txt.

The pitch is exactly four lines: Name, Hook, Core loop, Why replay.
Total length is kept under 120 words and 800 characters.
Only the standard library is used. Output is deterministic.
"""

import os

PITCH = (
    "Name: Coinflip Cartographer\n"
    "Hook: Every coin flip redraws the room you are standing in, "
    "and the coin always lands on the side you did not want.\n"
    "Core loop: Flip, sprint through the reshuffled corridor, and grab "
    "the exit key before your next flip strands you in a dead end.\n"
    "Why replay: Each run draws 3 of 12 room tiles, 1 of 6 coin "
    "curses, and 3 hidden exits, so no two runs share a layout, "
    "a curse, or an exit; the daily seed deals everyone the same "
    "map to race."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
