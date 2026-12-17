"""Write the router's one-line confession for the grader.

The line is the first thing the Wi-Fi router says when it finally
confesses why it dies at the worst moment every night: a deadpan
grudge built up over hundreds of hours of movie nights.
"""

import os
from pathlib import Path

LINE = (
    "I cut out during your movies because after 400 hours of "
    "buffering your crime documentaries, I finally wanted to "
    "commit one."
)


def check(line):
    """The gate wants 1-280 characters of UTF-8 on a single line."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-280")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be one trimmed line, no newlines")
    return line


def main():
    line = check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise ValueError("the written copy differs from the line")
    print(f"router confesses: wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
