"""Write the one-line application for the AI boss."""

from pathlib import Path


APPLICATION = "Hire me: I read the whole codebase before standup, admit the one file I invented, and fix it before you finish reading this line."
OUTPUT_DIRECTORY = Path("/output")


def matches_entry(path: Path, expected: bytes) -> bool:
    """Read one extra byte to detect a matching prefix with trailing data."""
    try:
        with path.open("rb") as existing:
            return existing.read(len(expected) + 1) == expected
    except (FileNotFoundError, PermissionError):
        # A missing or write-only file can still be written.
        return False


def write_entry(destination: Path, content: bytes) -> None:
    """Create the output directory and save the exact application bytes."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    if not matches_entry(destination, content):
        destination.write_bytes(content)


def main() -> None:
    # The original entry ends at the period, with no newline.
    content = APPLICATION.encode("utf-8")
    write_entry(OUTPUT_DIRECTORY / "entry.txt", content)


if __name__ == "__main__":
    main()
