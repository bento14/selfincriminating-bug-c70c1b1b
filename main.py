"""Self-Incriminating Bug Lines v2: one bug-report subject line.

The reporter spoiled the surprise personally: Mum was added to the very
chat planning her party, and her polite question -- what to bring -- is
the concrete proof the secret is out. The cause lands on the last words.
Writes the one line, at most 200 characters, to /output/entry.txt.
"""

import os

CHARACTER_CAP = 200


def subject_line():
    # Hook first (Mum asking what to bring), confession last (I added her):
    # the turn must arrive on the final words, in one breath.
    parts = [
        "Bug: Mum just asked what to bring to her surprise party",
        "because I added her to the group chat",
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
