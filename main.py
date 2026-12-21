"""A text from dad, written as a one-liner entry.

The comedy is dad logic applied to a router problem: unplug things
at random, report back like it is a military operation, then wait
for orders. The fridge and toaster have nothing to do with WiFi,
and that confident irrelevance is the whole joke.
"""

from pathlib import Path

LINE = "WiFi's down. I've unplugged the fridge and the toaster. Standing by for further instructions."
OUTPUT = Path("/output/entry.txt")


def check(line: str) -> str:
    # Keep dad's report to one line, like a real text message.
    assert "\n" not in line, "entry must be a single line"
    assert 0 < len(line) <= 140, "entry is empty or too long"
    return line


def main() -> None:
    check(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
