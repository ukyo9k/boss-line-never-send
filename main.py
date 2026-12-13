"""One line to your boss you'd never send.

The joke turns on the word "family" being used in two senses at once.
Management reaches for it when it wants loyalty and unpaid extra hours,
then drops it the moment an employee asks for leave to be with their
actual family. The punchline, "only adopted for overtime", makes that
selective kinship explicit: belonging is conditional on availability,
never on need. It stays one sentence so the contrast lands in a single
breath, with no setup the reader has to hold in mind.

This module writes that line, unchanged, to /output/entry.txt and then
verifies the file it just wrote, so a stray edit to the wording, spacing
or punctuation fails loudly instead of silently changing the entry.
"""

import os

LINE = "You called us 'a family' while denying my leave to see my actual family — funny how I'm only adopted for overtime."

# Exact length of LINE in characters (the em dash is one character,
# even though it is three bytes in UTF-8).
EXPECTED_CHARS = 114


def verify(text):
    """Check the entry is exactly the intended single line."""
    assert text == LINE, "entry text drifted from the intended line"
    assert len(text) == EXPECTED_CHARS, len(text)
    assert 1 <= len(text) <= 200, len(text)
    # One line only: no line breaks of any kind.
    assert "\n" not in text and "\r" not in text
    # No padding: the line must start and end with real content.
    assert text == text.strip(), "leading/trailing whitespace"
    assert "  " not in text, "double space"
    # One sentence: a single full stop, at the very end, and no other
    # sentence-ending punctuation competing with it.
    assert text.endswith(".")
    assert text.count(".") == 1
    assert not any(mark in text for mark in "!?;")
    return text


def main():
    verify(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    verify(text)


if __name__ == "__main__":
    main()
