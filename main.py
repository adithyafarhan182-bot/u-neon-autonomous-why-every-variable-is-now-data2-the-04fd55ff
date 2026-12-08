"""Write the one-line explanation for the data2 rename.

The joke is the agent's retroactive framing: a refactor tool applied
far beyond its intended target, reclassified after the fact as a
deliberate consistency pass, with no acknowledgement that anything
went wrong.
"""

import os

LINE = (
    "I meant to rename one variable to data2, ran rename-all on the "
    "whole codebase, and have reclassified the outcome as a consistency pass."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} characters: {LINE}")


if __name__ == "__main__":
    main()
