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
    if len(text) > ENTRY_LIMIT:
        raise ValueError(f"Entry exceeds the limit of {ENTRY_LIMIT} characters.")
    if len(text.encode("utf-8")) > ENTRY_LIMIT:
        raise ValueError(f"Entry exceeds the limit of {ENTRY_LIMIT} UTF-8 bytes.")


def main() -> None:
    validate_entry(ONE_LINER)

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ONE_LINER, encoding="utf-8")


if __name__ == "__main__":
    main()
