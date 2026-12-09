"""Your Cat's One-Line Review of Your Life: write it to /output/entry.txt.

The review: one star — fed at 6, 3 a.m. concerts slept through, and the
human pays rent for a chair the cat also owns.
"""

import os

ENTRY = (
    "One star: the human feeds me at 6, sleeps through my 3 a.m. concerts, and calls a cardboard box 'not a bed' while paying rent for a chair I also own."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 199 characters, not only whitespace."""
    assert 1 <= len(text) <= 199, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text.startswith("One star"), "a review opens with its star rating"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
