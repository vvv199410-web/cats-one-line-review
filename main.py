"""Your Cat's One-Line Review of Your Life: write it to /output/entry.txt.

The review (Gemini round 3): blessed with opposable thumbs, yet four
agonizing minutes to pop a tin at 5 a.m. — two stars, and the thumbs
are the only reason it is not one.
"""

import os

# Round 3: "blessed with opposable thumbs" is the verdict; keep it blunt.
ENTRY = (
    "2/5 stars: my can opener was blessed with opposable thumbs yet still takes four agonizing minutes to pop a tin at 5 a.m."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 199 characters, not only whitespace."""
    assert 1 <= len(text) <= 199, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "can opener" in text, "the review's verdict targets the can opener"


# The review is one line; the cat does not do follow-ups.
# (Two stars, not one: the opposable thumbs buy a little grace.)
def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
