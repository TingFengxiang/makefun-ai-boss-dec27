"""Write the one-line application for the AI boss."""

from pathlib import Path


ENTRY_PATH = Path("/output/entry.txt")
APPLICATION = "Hire me: I read the whole codebase before standup, admit the one file I invented, and fix it before you finish reading this line."


def encode_entry(line: str) -> bytes:
    """Preserve the draft's final period as the last byte."""
    if not line or line.splitlines() != [line]:
        raise ValueError("Expected one nonempty line without a line break")
    return line.encode("utf-8")


def write_entry(destination: Path, line: str) -> None:
    """Validate the line before creating or overwriting the output file."""
    content = encode_entry(line)
    destination.parent.mkdir(parents=True, exist_ok=True)
    written = destination.write_bytes(content)
    if written != len(content):
        raise OSError(
            f"Incomplete write to {destination}: {written} of {len(content)} bytes"
        )


def main() -> None:
    write_entry(ENTRY_PATH, APPLICATION)


if __name__ == "__main__":
    main()
