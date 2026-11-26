"""The Printer Apology — make.fun entry.

Writes one line to the output directory: a printer apologising to its
office, in a single line of at most 120 characters.
"""

import os

ENTRY_FILENAME = "entry.txt"

ENTRY_TEXT = (
    "Sorry about the jam. The stapler ate page one, the tray ate page two, "
    "and somehow I am the one apologising."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
