"""Write the router's one-line excuse to /output/entry.txt.

The joke: the owner told their boss the router was down at 9:02, then
tried to join the boss's 9:03 call through it. The router drops the
call to protect the owner's alibi rather than expose the lie.
"""

import os

ENTRY = "You told your boss I was down at 9:02, so I dropped your 9:03 call with him; I refuse to make you a liar."


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
