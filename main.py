#!/usr/bin/env python3
"""Write one sunscreen sales line for a vampire, at most 199 characters.

The program holds a single fixed line and writes it to
/output/entry.txt, so repeated runs agree byte for byte. The line is
first-person and deadpan: a vampire who stopped catching fire, a
bottle that outlasts a coffin lining, and a noon beach wedding filed
anywhere but under attempted murder.
"""

import os

# One line, 196 characters: the pitch is the math, the joke is the filing.
ENTRY = (
    "I stopped catching fire the day I switched to SPF 50. "
    "One bottle lasts 214 years, costs less than a coffin lining, "
    "and lets me attend a noon beach wedding without filing it "
    "under attempted murder."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 199


def main() -> None:
    size = len(ENTRY)
    if ENTRY != ENTRY.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-199")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
