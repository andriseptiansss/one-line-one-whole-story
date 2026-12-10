"""One Line, One Whole Story (make.fun bounty).

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a single line that holds a complete tiny story — a character, a turn,
and an ending that lands.

Deterministic: no network, no clock, no randomness. The story itself is
one constant at the top, so it is easy to change.
"""
import os
from pathlib import Path

# --- The story (edit this constant to change the entry) ---
# Arc: character Mara, turn the train doors opening in Kraków, ending the
# suitcase packed at nine — the last words reframe the whole line: she was
# never the one leaving.
TEXT = (
    "Mara rehearsed her goodbye for eleven years, then the train doors "
    "opened in Kraków and her father was already holding the suitcase "
    "she had packed at nine."
)


# The bounty scores one short text: one line, one whole story.
# Fail loudly instead of submitting an empty or over-long entry.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 240


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if text.strip() != text or not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry text must be a single line")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
