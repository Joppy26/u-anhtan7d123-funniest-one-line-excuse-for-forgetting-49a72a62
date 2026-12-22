"""Deterministic MakeFun entry: funniest one-line excuse for forgetting to reply."""

import os

ENTRY = "Sorry, I read your message in my head, replied there, and my brain marked it sent before my thumbs got the memo."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
