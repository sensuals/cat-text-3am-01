"""Cat Text 3 A.M. entry.

Writes exactly one line of text to /output/entry.txt: the text a cat
sends its human at 3 A.M. The line is fixed, so every run in the
no-network sandbox writes exactly the same bytes.
"""

from pathlib import Path

ENTRY = (
    "wake up. i'm in the christmas tree, the angel is down, "
    "and i'm wearing tinsel. bring a ladder, not questions."
)
DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 120


def check_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    check_entry(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
