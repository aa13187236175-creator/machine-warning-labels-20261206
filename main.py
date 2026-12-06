#!/usr/bin/env python3
"""Write one entry line to /output/entry.txt.

Entry for a make.fun one-liner bounty.
"""

import os

LINE = "WARNING: This AI has reviewed your search history and officially trusts you less than your mother does."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
