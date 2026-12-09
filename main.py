"""Your Cat's One-Line Review of Your Life: write it to /output/entry.txt.

The review (Gemini round 2): nine hours hunting, home without a
single dead pigeon, and the human still buys off-brand tuna —
the can opener would be fired.
"""

import os

# Round 2: "fire the can opener" is the management verdict; keep it blunt.
ENTRY = (
    "You hunt for nine hours, return without a single dead pigeon, and still buy the off-brand tuna; if I ran your life, I'd fire the can opener, you'd be on the porch."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 199 characters, not only whitespace."""
    assert 1 <= len(text) <= 199, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "can opener" in text, "the review's verdict targets the can opener"


# The review is one line; the cat does not do follow-ups.
def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
