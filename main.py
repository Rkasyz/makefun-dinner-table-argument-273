"""The Dinner Table Argument Line — make.fun entry #273.

Writes one sharp, funny sentence stating an unpopular food opinion
to <output_dir>/entry.txt, then re-reads the file and verifies the
competition gate: UTF-8 text, 1-180 characters, not only whitespace,
a single line, no trailing newline.

Python 3.13, standard library only.
"""

import os

ENTRY = "Soup is not a meal, it's a hot drink that lied on its resume."

MAX_CHARS = 180


def output_path() -> str:
    """Output file path: MAKEFUN_OUTPUT_DIR or /output, per the kit."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def verify(text: str) -> None:
    """Guard: the entry must satisfy the gate before and after writing."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text.strip() != text:
        raise ValueError("entry must not start or end with whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    verify(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written file does not match the entry")
    verify(written)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
