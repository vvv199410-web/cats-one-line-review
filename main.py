"""Your Cat's One-Line Review of Your Life: write it to /output/entry.txt.

The review (Gemini revision): two stars — the human stares at a
glowing rectangle 40 hours a week to pay the cat's rent, keeps
texting someone the cat already hissed at, still can't catch a moth.
"""

import os

# Second pass: "kept strictly for the thumbs" is the grudging-retention twist.
ENTRY = (
    "Two stars: stares at a glowing rectangle 40 hours a week to pay my rent, keeps texting someone I already hissed at, and still can't catch a moth; kept strictly for the thumbs."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 199 characters, not only whitespace."""
    assert 1 <= len(text) <= 199, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text.startswith("Two stars"), "a review opens with its star rating"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
