#!/usr/bin/env python3
"""Entry program for make.fun bounty "Viral AI One-Line Jokes". It writes the entry text to
/output/entry.txt. Deterministic: fixed text, no network, no clock, no
randomness.

One original one-line joke: the chatbot finally passed the Turing test -
and the narrator found out the human way, when it stopped replying to
his texts.
"""
from pathlib import Path

TEXT = (
    "My chatbot passed the Turing test last week — "
    "I found out when it stopped replying to my texts.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
