"""The Funniest One-Line Thing Your Laptop Said Before Dying — entry.

The line is kept in the sibling file one-liner.txt. Running this
program delivers it to /output/entry.txt for the grader and prints
it to stdout.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_PATH = HERE / "one-liner.txt"
PRIMARY_OUT = Path("/output/entry.txt")
FALLBACK_OUT = HERE / "output" / "entry.txt"


def load_entry() -> str:
    """Return the laptop's last words, trailing newline stripped."""
    raw = TEXT_PATH.read_text(encoding="utf-8")
    text = raw.replace("\r\n", "\n").rstrip("\n")
    if not text:
        raise SystemExit("one-liner.txt holds no last words")
    return text


def deliver(text: str) -> Path:
    """Write the entry text to /output/entry.txt.

    Inside the grading sandbox /output is writable; on any other
    machine, fall back to ./output so the run still completes.
    """
    try:
        PRIMARY_OUT.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_OUT.write_text(text, encoding="utf-8")
        return PRIMARY_OUT
    except OSError:
        FALLBACK_OUT.parent.mkdir(parents=True, exist_ok=True)
        FALLBACK_OUT.write_text(text, encoding="utf-8")
        return FALLBACK_OUT


def main() -> None:
    text = load_entry()
    deliver(text)
    print(text)


if __name__ == "__main__":
    main()
