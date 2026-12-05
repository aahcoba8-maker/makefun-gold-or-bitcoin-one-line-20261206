"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt, or to
/output/entry.txt when the variable is not set. Deterministic, no
network access, no arguments, standard library only.
"""

import os

ENTRY = (
    "Gold: Bitcoin lost 26% in 3 days and needs a 35% rally to recover, "
    "while gold holds $3,751 \u2014 it won't double, but a vault isn't meant to."
)

MAX_CHARS = 140


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        raise SystemExit("entry must be 1-140 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
