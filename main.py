"""Write one funny excuse for hitting snooze to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 120 characters on a single line.
This program validates its line before writing and falls back to a
shorter excuse if the main line ever breaks those limits.
"""

import os

MAX_CHARS = 120

LINE = (
    "I snoozed because my duvet held me hostage; negotiations "
    "had only just secured one leg's release."
)

FALLBACK = "My duvet held me hostage; snoozing was the negotiated release."


def valid(text: str) -> bool:
    # Reserve one character for the trailing newline, so the file
    # stays within the cap whether or not the gate counts it.
    return (
        1 <= len(text) < MAX_CHARS
        and "\n" not in text
        and "\r" not in text
        and bool(text.strip())
    )


def choose_line() -> str:
    if valid(LINE):
        return LINE
    if valid(FALLBACK):
        return FALLBACK
    return "Five more minutes."


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(choose_line() + "\n")


if __name__ == "__main__":
    main()
