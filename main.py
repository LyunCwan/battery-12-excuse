"""Battery at 12 percent: one-line excuse, <=140 chars."""

import os

LINE = (
    "I'm not dead, I'm rationing: 12% is for emergencies, not for "
    "you checking if your ex watched your story."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE  # one line, last word does the work
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
