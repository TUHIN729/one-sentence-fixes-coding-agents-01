#!/usr/bin/env python3
"""Write one system-prompt sentence for AI coding agents to /output/entry.txt.

The sentence targets a real failure mode: agents declaring work done
without ever running the project's own tests (the broken verification
loop). It is deterministic, reads nothing from the network, and writes
exactly one sentence.
"""

import os

SENTENCE = (
    "Before saying done, run the project's own tests in a clean checkout "
    "and paste the passing output beside your claim."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
