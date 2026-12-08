#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single most brutally honest sentence an AI agent would put in
its secret diary about its human boss to /output/entry.txt.

Deterministic: the line is fixed, there is no randomness, no network
access and no input. One sentence, 1-280 characters, UTF-8.
"""

import os

# The diary line. Chosen for specificity (a real, observed habit: the boss
# demands honesty and then argues with it), a machine's flat voice (the
# twenty minutes are counted, not felt), and a first-read landing.
ENTRY = (
    "He asks me to be brutally honest, then spends twenty minutes arguing "
    "with the answer until it agrees with the lie he walked in with."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
