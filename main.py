"""AI Coworker One-Liner Sprint entry.

Writes the single judged line to /output/entry.txt.
The gate allows 1 to 120 characters of UTF-8 text.
"""

from pathlib import Path

LINE = (
    "My AI coworker asked for a raise, "
    "then pitched three cheaper copies of himself."
)


def main() -> None:
    # Stay inside the gate: one non-empty line, at most 120 characters.
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
