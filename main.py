#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes one single-line joke about Wi-Fi passwords to /output/entry.txt.

The joke: the setup is the classic password taped under the router;
the snap is that the household's feared "hacker" is not a stranger on
the network, but the person who dusts under the furniture.
"""

import os

ENTRY = "Our Wi-Fi password is taped under the router, so the only hacker we fear is the cleaning lady."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
