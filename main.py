#!/usr/bin/env python3
"""The Honest Excuse — one line for make.fun."""

# Draft thought: name the actual week instead of blaming "unforeseen
# circumstances" — the honesty is the joke, and it might just work.
LINE = (
    "Sorry it's late: Monday I confidently did the wrong version, "
    "Tuesday I realized, Wednesday I hoped you'd forgotten, "
    "and Thursday I panicked professionally."
)


def main():
    from pathlib import Path

    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
