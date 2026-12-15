"""The Fridge Texts at 3AM — one line, written to /output/entry.txt.

The joke is built from the most recognisable 3am kitchen ritual there
is: opening the fridge, taking nothing, and just standing in the
light. The fridge reads it correctly — part snack run, part company —
and says so, dryly, the way a needy appliance would text.
"""

from pathlib import Path

# Gate: UTF-8, 1..160 characters, not only whitespace.
MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")

# Lowercase, like a real text. Three beats: the hour, the repeated
# stare, and the fridge naming what the visit was really for.
MESSAGE = (
    "it's 3am, third time you've opened me just to stare. "
    "either eat the cheese or admit you came for the light and the company."
)


def check(message: str) -> str:
    """Return the message unchanged, or raise if it would fail the gate."""
    if not message.strip():
        raise ValueError("entry must not be blank")
    if len(message) > MAX_CHARS:
        raise ValueError(f"entry is {len(message)} chars, cap is {MAX_CHARS}")
    message.encode("utf-8")  # raises on anything unencodable
    return message


def deliver(message: str, destination: Path = OUTPUT_PATH) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(message, encoding="utf-8")
    return destination


def main() -> None:
    deliver(check(MESSAGE))


if __name__ == "__main__":
    main()
