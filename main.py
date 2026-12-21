# Text From Dad entry: one fixed one-liner.
# Writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
# outside the grader's container). Standard library only, deterministic.

import os
from pathlib import Path

LINE = "WiFi's down. I've unplugged the fridge and the toaster. Standing by for further instructions."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert LINE.strip(), "line must not be only whitespace"
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
    Path(OUTPUT_DIR, "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
