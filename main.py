"""One Word for the Boss — make.fun entry.

Writes exactly one word describing a boss to /output/entry.txt.

The winning word is "Replyaller": the boss who hits reply-all on every
email and CCs the whole company. One word, no caption needed — everyone
who has worked under one recognises it instantly.
"""

import os

WORD = "Replyaller"


def validate(word):
    """Strictly enforce the bounty gate for a single-word entry.

    The gate requires: exactly ONE word (no whitespace at all),
    1-30 characters, UTF-8 text, not only whitespace. Anything else
    raises ValueError.

    Hardened beyond the bare gate: a word must contain at least one
    letter, so punctuation-only ("!!!"), digits-only ("12345") and
    symbol-only strings are rejected, and control characters are
    rejected too — none of those is a word describing a boss.
    """
    if not isinstance(word, str):
        raise ValueError("entry must be a string")
    if not word:
        raise ValueError("entry must not be empty")
    if len(word) > 30:
        raise ValueError("entry must be at most 30 characters")
    if word.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word (no whitespace)")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in word):
        raise ValueError("entry must not contain control characters")
    if not any(ch.isalpha() for ch in word):
        raise ValueError("entry must contain at least one letter")
    return word


def main():
    word = validate(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
