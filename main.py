"""One-line excuse entry: cat sat on the shoes.

Writes the excuse to /output/entry.txt (the judged artifact, UTF-8,
1-159 characters) and prints it to stdout as well.
"""
import os

LINE = (
    "Running late — my cat preheated both shoes all morning, then refused "
    "to vacate them for my 9 a.m., so I'm delayed by excellent customer service."
)


def main():
    assert 1 <= len(LINE) <= 159, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
