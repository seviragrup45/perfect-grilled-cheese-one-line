"""Generate the competition entry for the perfect grilled cheese one-line recipe."""

from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200

ENTRY = (
    "On low (3/10), dry-toast two 1/2-in sourdough insides 1 min, add 1 oz each "
    "grated sharp cheddar and Gruyère, butter each outside (1 tsp), cover 4 min, "
    "flip uncovered 3 min, and rest 2 min on a rack."
)


def validate_entry(text: str) -> str:
    """Validate UTF-8 encoding, length bounds, and non-whitespace content."""
    if not isinstance(text, str):
        raise TypeError("Entry must be a string.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    text.encode("utf-8")
    length = len(text)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        raise ValueError(
            f"Entry length must be {MIN_CHARS} to {MAX_CHARS} characters, got {length}."
        )
    return text


def write_entry(output_path: Path) -> int:
    """Validate and write the entry text to output_path as UTF-8."""
    validated = validate_entry(ENTRY)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validated, encoding="utf-8")
    return len(validated)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        print(f"Usage: python3 {Path(sys.argv[0]).name} [output_path]", file=sys.stderr)
        return 2
    target = Path(args[0]) if args else DEFAULT_OUTPUT
    write_entry(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
