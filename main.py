#!/usr/bin/env python3
"""Write one loading screen tip for surviving everyday adult life.

The tip is a single sentence of at most 25 words, written to
/output/entry.txt (the directory is created if needed).
"""

import os

TIP = "Tip: Replace the empty toilet roll now, while your pants are still up."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
