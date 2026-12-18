"""Before Your Brother Wakes"""

from pathlib import Path

LINE = "I ate it because the tree lights blinked twice, Morse code for 'before your brother wakes.'"


def main() -> None:
    if not LINE.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if LINE != LINE.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
