"""The One-Sentence Office Joke-Off entry.

Writes a single office-life joke to /output/entry.txt.
"""

import os

# One sentence, 124 characters: a fridge mystery nobody dares to close.
JOKE = "Someone labeled their lunch in the office fridge 'evidence' — it's been three weeks, and the investigation is still ongoing."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
