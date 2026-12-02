"""Name the Final Boss — make.fun entry.

Writes one original final-boss name to /output/entry.txt.
The name is a single line of plain text: three words, seventeen
characters, no trailing newline, so the gate (1-60 UTF-8 chars,
not only whitespace) passes exactly.
"""

import os

BOSS_NAME = "The Last Canticle"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(BOSS_NAME)


if __name__ == "__main__":
    main()
