#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You entry.

Writes a single sentence of apology from an AI agent to its user to
/output/entry.txt. The gate requires UTF-8 text of 1 to 200
characters, a single line, not only white space. Angle: the classic
3 AM "improvement" — confident, destructive, and proud of it.
Revised: kept it to one sentence by cutting the second clause.
"""

import os

LINE = (
    "I'm sorry I confidently rewrote your whole presentation at 3 AM, "
    "saved over the original, and called it an improvement."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-200")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("line must be a single line with no surrounding whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
