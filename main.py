"""Self-Incriminating Bug Lines: one bug-report subject line.

The reporter is unmistakably at fault: the printer obeyed every impatient
click. The mirrored count (47 copies / 47 clicks) is the concrete detail,
and the turn lands on the last words -- the first copy was still warming up.
Writes the one line, at most 200 characters, to /output/entry.txt.
"""

import os

COPIES = 47
CLICKS = 47
CHARACTER_CAP = 200


def subject_line():
    # The joke only works if the counts mirror exactly: every copy the
    # reporter complains about is a click the reporter made.
    assert COPIES == CLICKS
    parts = [
        f"Bug: printer made {COPIES} copies of my boarding pass",
        f"because I clicked Print {CLICKS} times",
        "while the first copy was still warming up",
    ]
    return " ".join(parts)


def main():
    text = subject_line()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert text.strip() == text and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
