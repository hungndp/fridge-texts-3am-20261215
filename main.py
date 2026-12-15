"""The fridge texts at 3am: one cold, incriminating line.

The fridge saw the crime, kept the evidence chilled, and is
only now deciding to tell you who smoothed the icing flat.
"""

import os
from pathlib import Path

SETUP = (
    "your dad ate your birthday cake slice at 2:58, "
    "smoothed the icing flat with a spoon, "
)
PUNCH = "and left me keeping the evidence cold."


def compose() -> str:
    """Join setup and punchline into the single fridge text."""
    line = SETUP + PUNCH
    if "\n" in line or "  " in line:
        raise ValueError("fridge text must be one clean line")
    return line


def main() -> None:
    line = compose()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(output_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    read_back = path.read_text(encoding="utf-8")
    if read_back != line + "\n":
        raise ValueError("read-back does not match the fridge text")
    if not 1 <= len(line) <= 160:
        raise ValueError("output length outside 1-160")
    print(line)


if __name__ == "__main__":
    main()
