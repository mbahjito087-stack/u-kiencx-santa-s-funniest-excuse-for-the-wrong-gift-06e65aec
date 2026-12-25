"""Santa's funniest excuse for delivering the wrong gift.

Writes one short line in Santa's own cheerful, flustered voice to
/output/entry.txt, falling back to output/entry.txt when /output
is not available (for example, when run locally).
"""

from pathlib import Path

ENTRY = (
    "Ho ho ho, sorry, kiddo: Rudolph's nose went into airplane "
    "mode, so I followed the other glowing red light and swapped "
    "your bike for a traffic cone."
)


def main() -> None:
    """Write the entry line to the grader's output path."""
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
