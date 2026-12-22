"""The Strangest Gift Tag Under the Christmas Tree.

Writes a single funny, original, fictional Christmas gift tag
to entry.txt in the output directory.
"""

import os

TITLE = "The Strangest Gift Tag Under the Christmas Tree"

# 106 characters: within the 1-120 character entry gate.
ENTRY = (
    "To Grandma: the dentures you left at my wedding. "
    "The cake was lovely. Please stop mailing them back to me."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
