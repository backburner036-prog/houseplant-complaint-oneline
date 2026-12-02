"""The Houseplant's Complaint, One Line — make.fun bounty u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.

Deterministic program: writes a single one-line text message (15 words,
83 characters) to /output/entry.txt, with no trailing newline.

The line (chosen in ANALISA.md after screening 8 candidates against the
judge's five weighted criteria, and against 112+ live entries in the field)
is the plant's deadpan text to its owner after a week without water: it has
eaten its own dead leaves for moisture, declares itself a cannibal, and
closes with a dry accusation — "Congratulations."
"""

TEXT = "I have eaten my own dead leaves for moisture. I am now a cannibal. Congratulations."


def check_len(text: str) -> int:
    """Return the character count, asserting the 1..140 gate and <=20 words.

    Also rejects whitespace-only text and any newline inside the entry,
    so the output is guaranteed to be exactly one non-blank line.
    """
    assert text.strip(), "entry must not be whitespace-only"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    n = len(text)
    assert 1 <= n <= 140, f"entry must be 1-140 chars, got {n}"
    words = len(text.split())
    assert 1 <= words <= 20, f"entry must be 1-20 words, got {words}"
    return n


def main() -> None:
    n = check_len(TEXT)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Round-trip verification: read back and compare exactly.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "round-trip mismatch"
    print(TEXT)
    print(f"OK: wrote {n} chars ({len(TEXT.split())} words) to /output/entry.txt")


if __name__ == "__main__":
    main()
