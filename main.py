#!/usr/bin/env python3
"""Write one funny line about deploying code on a Friday.

The joke avoids the stock "never deploy on Friday" warning and the
usual rollback/weekend-work phrasing. Instead it lands on the very
specific dread every deployer knows: for the next two days, every
phone buzz is a coin flip between something harmless and an incident.
"""

import os

LINE = (
    "Deploy Friday at 4:59 and your phone becomes a slot machine "
    "all weekend: every buzz is Mom or a SEV-1."
)


def candidate_paths():
    """Yield output locations, most preferred first."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield os.path.join(env_dir, "entry.txt")
    yield "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    yield os.path.join(here, "entry.txt")


def main():
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
