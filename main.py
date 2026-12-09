from pathlib import Path

LINE = "Miso, a one-eared orange tabby, sleeps in the empty rice cooker, screams at closed bathroom doors, and once hid my keys inside a slipper she then guarded like prey."


def validate_line(line: str) -> None:
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert len(line) <= 200, "entry must be at most 200 characters"


def main() -> None:
    validate_line(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
