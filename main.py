"""Write the two-hours-late excuse text to /output/entry.txt."""

import os

LINE = (
    "So sorry - my alarm and I had a falling out, "
    "and it chose the silent treatment. On my way now."
)


def main() -> None:
    assert 1 <= len(LINE.split()) < 25, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
