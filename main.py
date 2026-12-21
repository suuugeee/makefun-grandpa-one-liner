"""Writes Grandpa's validated one-liner to /output/entry.txt."""

from pathlib import Path

ENTRY_LIMIT = 120

ONE_LINER = (
    "Kids, my hearing aids paired with Grandma's GPS in church. "
    "Forty minutes of 'make a U-turn.' Best sermon in years."
)


def validate_entry(text: str) -> None:
    """Check the contest and coordinator's output requirements."""
    if not text.strip():
        raise ValueError("Entry must not be blank.")
    if text.splitlines() != [text]:
        raise ValueError("Entry must be exactly one line.")

    character_count = len(text)
    if character_count > ENTRY_LIMIT:
        raise ValueError(
            f"Entry has {character_count} characters, exceeding the limit of {ENTRY_LIMIT}."
        )

    utf8_byte_count = len(text.encode("utf-8"))
    if utf8_byte_count > ENTRY_LIMIT:
        raise ValueError(
            f"Entry has {utf8_byte_count} UTF-8 bytes, exceeding the limit of {ENTRY_LIMIT}."
        )


def main() -> None:
    validate_entry(ONE_LINER)

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ONE_LINER, encoding="utf-8")


if __name__ == "__main__":
    main()
