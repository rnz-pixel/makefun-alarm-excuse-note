from pathlib import Path

LINE = "Please excuse him; he's still asleep. My fault — after 214 perfect 6:30s, I spent 6:29 rehearsing this note. The apology is on time."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
