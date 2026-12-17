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


def main():
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"router confesses: wrote {target} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
