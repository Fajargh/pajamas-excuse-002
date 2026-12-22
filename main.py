"""The Funniest One-Line Excuse for Wearing Pajamas All Day.

Writes exactly one line (1-200 characters) to /output/entry.txt,
falling back to a local entry.txt if /output is not writable,
and prints the line.
"""

import os

LINE = (
    "I did get dressed — I'm just on call for naps, like a firefighter, "
    "and nobody wants me fumbling with jeans during a nap emergency."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
