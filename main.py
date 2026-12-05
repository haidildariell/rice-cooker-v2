"""Rice Cooker v2 -- make.fun entry generator.

Writes one first-person line, spoken by the rice cooker, to
/output/entry.txt. Standard library only. Deterministic. No network
access, no file reads outside this repository.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = (
    'Every night at 2:47 a.m. she dumps cold rice into me and hits "warm," '
    "expecting miracles, but I'm just a pot with a light on her sad spoon."
)

MAX_CHARS = 140


def validate(text):
    """The entry must be exactly one line of 1-140 UTF-8 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text)))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    line = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
