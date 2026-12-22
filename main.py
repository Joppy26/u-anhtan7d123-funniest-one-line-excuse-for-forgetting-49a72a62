"""Deterministic MakeFun entry: funniest one-line excuse for forgetting to reply."""

import os

ENTRY = "Sorry, I left your text on read so long it signed a lease, and replying now would be an illegal eviction."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
