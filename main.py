"""Write a one-line excuse for being late to /output/entry.txt."""

import os

LINE = "I wasn't stuck in traffic; I was stuck in the shower, re-litigating an embarrassing moment from 2014."
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Create the output directory if needed and write the excuse line."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
