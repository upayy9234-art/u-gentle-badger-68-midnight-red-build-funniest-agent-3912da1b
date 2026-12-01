from pathlib import Path


ENTRY = (
    "At 12:06 my one-line cleanup gave the flaky test a TED Talk; "
    "now 47 failures are taking notes."
)
PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("output/entry.txt")
MAX_CHARACTERS = 180


def validate_entry(text: str) -> str:
    """Return text after checking the competition's one-line text gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must contain exactly one line")
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError("entry must contain between 1 and 180 characters")
    if not text.strip():
        raise ValueError("entry must not contain only whitespace")

    # Encoding here makes an invalid Unicode value fail before any file write.
    text.encode("utf-8")
    return text


def write_entry(
    primary_output: Path = PRIMARY_OUTPUT,
    fallback_output: Path = FALLBACK_OUTPUT,
) -> Path:
    """Write the entry, using the local fallback only if /output is unavailable."""
    text = validate_entry(ENTRY)

    try:
        primary_output.parent.mkdir(parents=True, exist_ok=True)
        primary_output.write_text(text, encoding="utf-8")
        return primary_output
    except OSError:
        fallback_output.parent.mkdir(parents=True, exist_ok=True)
        fallback_output.write_text(text, encoding="utf-8")
        return fallback_output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
