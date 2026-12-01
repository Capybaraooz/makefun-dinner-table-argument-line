"""Write one dinner-table argument line to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 180 characters on a single line,
so the line is validated before it is written out.
"""

import os

LINE = "Sharing fries is a tax on whoever ordered properly."
MAX_CHARS = 180
MAX_WORDS = 25


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry is over {MAX_WORDS} words")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
