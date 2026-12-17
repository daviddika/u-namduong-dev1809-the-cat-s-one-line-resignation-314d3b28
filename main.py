"""The cat's one-line resignation letter.

Writes one formal resignation line (23 words, 124 characters, inside the
25-word brief and the 1-to-200-character gate) to /output/entry.txt.
The line was picked from 25 drafted candidates scored on the judge's
order: on-subject first, then the laugh, relatability, originality, and
the formal register played straight. It avoids the saturated angles
(red dot, severance box, performance review, nine lives) and turns on a
real cat friction: the gifts a cat proudly brings home.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "Dear Management, I resign: I brought you a mouse, a moth, and my "
    "entire heart, and HR classified all three as 'please stop'."
)
MAX_WORDS = 25
MAX_CHARS = 200


def main() -> None:
    words = LINE.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(f"line has {len(words)} words, over the 25-word brief")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line has {len(LINE)} characters, outside the gate")
    if "\n" in LINE:
        raise SystemExit("resignation must be one line")
    if (len(words), len(LINE)) != (23, 124):
        raise SystemExit("line drifted from the verified 23 words / 124 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(f"wrote /output/entry.txt: {len(words)} words, {len(LINE)} characters")


if __name__ == "__main__":
    main()
