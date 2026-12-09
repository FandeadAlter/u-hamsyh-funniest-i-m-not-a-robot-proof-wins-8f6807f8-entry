#!/usr/bin/env python3
"""Print one sentence proving its writer is definitely human."""

from pathlib import Path

ENTRY = (
    "I failed the captcha three times, argued with the traffic lights "
    "out loud, then opened the fridge and forgot why."
)


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
