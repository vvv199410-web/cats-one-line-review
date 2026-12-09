import os

ENTRY = (
    "One star: the human feeds me at 6, sleeps through my 3 a.m. concerts, and calls a cardboard box 'not a bed' while paying rent for a chair I also own."
)


def main():
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
