"""The Printer Finally Answers — make.fun entry (program/v1).

Writes one original line of text — the office printer's comeback to
everyone staring at it — to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Deterministic, stdlib-only, no network, no input.

The line (107 characters):
    I jammed your boarding pass, your tax return, and your wedding vows
    — and every time, you blamed the Wi-Fi.
"""

import os

LINE = (
    "I jammed your boarding pass, your tax return, and your wedding vows "
    "\u2014 and every time, you blamed the Wi-Fi."
)


def main() -> None:
    # Gate: the bounty takes UTF-8 text of 1 to 240 characters, not only
    # whitespace. Fail loudly here rather than shipping a bad entry.
    if not 1 <= len(LINE) <= 240:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1-240")
    if not LINE.strip():
        raise SystemExit("entry line is only whitespace")
    LINE.encode("utf-8")  # must be valid UTF-8 text

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
