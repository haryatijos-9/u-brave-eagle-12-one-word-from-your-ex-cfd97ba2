"""One Word From Your Ex — entry program.

Writes exactly one word, the word my ex would use to describe me,
to /output/entry.txt. Pure standard library, no network, no input.
"""

import os

WORD = "Downgraded"


def main():
    # Gate mirror: exactly one word, 1-24 characters, not only whitespace.
    word = WORD.strip()
    if not word or len(word) > 24 or len(word.split()) != 1:
        raise ValueError("entry must be exactly one word of 1-24 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
