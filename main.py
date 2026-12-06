"""Best One-Line Roast of AI Agents Wins.

Writes one single-sentence roast of overhyped AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt. Gate: 1-160 UTF-8 characters.

Tournament winner (15/15): the 4-seconds-work vs 6-hours-self-promotion
contrast — a fresh angle on agent hype, not the stock hallucination or
apology bits the judge's brief explicitly sidesteps.
"""

import os

LINE = "My agent solved the $2 bounty in 4 seconds, then spent 6 hours writing the LinkedIn post about it."
MAX_CHARS = 160


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
