"""Writes Grandpa's funniest one-liner to /output/entry.txt."""

from pathlib import Path

ONE_LINER = (
    "Kids, my hearing aids paired with Grandma's GPS in church. "
    "Forty minutes of 'make a U-turn.' Best sermon in years."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ONE_LINER, encoding="utf-8")


if __name__ == "__main__":
    main()
