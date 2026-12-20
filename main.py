from pathlib import Path

MAX_LENGTH = 180
OUTPUT_DIR = Path("/output")
ENTRY_FILE = OUTPUT_DIR / "entry.txt"


def build_entry() -> str:
    return "Toast the dry noodles in a pat of butter until nutty and golden, then simmer with the seasoning packet: the broth turns smoky, rich, and glossy, clinging to every noodle."


def validate_entry(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("Entry text must not be blank")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"Entry text must be at most {MAX_LENGTH} characters")
    return text


def write_entry(text: str) -> None:
    validate_entry(text)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(text, encoding="utf-8")


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
