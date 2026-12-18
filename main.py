"""The Funniest Excuse for Missing a Meeting: writes the excuse line to /output/entry.txt."""

import os

LINE = (
    "I declined my own calendar invite to clear my morning, "
    "and it worked perfectly."
)


def main() -> None:
    assert 1 <= len(LINE) <= 150, "entry must fit the 1-150 character gate"
    assert len(LINE.split()) <= 20, "entry must be at most 20 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
