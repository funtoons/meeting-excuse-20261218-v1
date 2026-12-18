"""The Funniest Excuse for Missing a Meeting: writes the excuse line to /output/entry.txt."""

import os

LINE = (
    "I declined my own calendar invite to clear my morning, "
    "and it worked perfectly."
)


def validate(line: str) -> None:
    """Guard the one-liner gate so a stray edit cannot silently break it."""
    assert 1 <= len(line) <= 150, "entry must fit the 1-150 character gate"
    assert len(line.split()) <= 20, "entry must be at most 20 words"
    assert line.isascii(), "entry must be plain ASCII"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    # One sentence: exactly one terminal full stop, none in the middle.
    assert line.endswith("."), "entry must end with a full stop"
    assert line.count(".") == 1, "entry must be a single sentence"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
