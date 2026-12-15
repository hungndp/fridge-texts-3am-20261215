#!/usr/bin/env python3
"""Write the 3am text message a fridge sends its owner.

Competition contract: a single UTF-8 line of 1-160 characters written to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (fallback ``/output``).
Standard library only; deterministic output.
"""

import os
from pathlib import Path

# The fridge as tattletale: it watched the labelled pad thai get eaten in
# its own light and got left holding the empty box. The indignity is the
# punchline, so the line ends on "cold" and stops.
TEXT = (
    "not to snitch but your brother just ate the pad thai with your "
    "name on it in my light and left me the empty box to keep cold."
)

MIN_CHARS = 1
MAX_CHARS = 160


def output_file() -> Path:
    """Resolve entry.txt, honouring MAKEFUN_OUTPUT_DIR when set."""
    # An empty MAKEFUN_OUTPUT_DIR would resolve to the cwd; treat it as unset.
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def check(text: str) -> str:
    """Refuse anything outside the gate before it reaches disk."""
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one trimmed line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # gate is UTF-8; fail here, not at the scorer
    return text


def main() -> None:
    payload = (check(TEXT) + "\n").encode("utf-8")
    target = output_file()
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise RuntimeError("read-back mismatch after writing entry.txt")


if __name__ == "__main__":
    main()
