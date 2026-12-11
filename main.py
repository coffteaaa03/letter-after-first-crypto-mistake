#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake (make.fun entry).

Writes one short, warm letter to a friend who has just made their first
crypto mistake to /output/entry.txt.
Self-contained: no network, no secrets, no files outside the repo.
"""

import os

ENTRY = """Dear Zoe,
You put $200 into that memecoin at lunch because your group chat would not stop talking about it, and by dinner it had halved. I have been that person, refreshing the price and hoping.
The lesson I keep: if you only want it because everyone else does, wait 24 hours. If you still want it tomorrow, once the noise has gone quiet, then think again.
You did not lose $100 because you are dumb. You lost it because hype is loud. Next time, let the quiet decide. I am proud you told me.
— Jess"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
