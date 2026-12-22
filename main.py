#!/usr/bin/env python3
"""Text From Dad: one reply, three dad reflexes.

The line stacks the classic dad moves in one breath: deflect
to Mum, issue car maintenance orders nobody asked for, demand
a safe-arrival call, then proudly announce that the texting
itself worked. Blunt, warm, instantly recognisable.
"""

import os

LIMIT = 160
LINE = ("Your mother says ask you. I say check the oil, eat "
        "something green, and call when you get there - and "
        "yes, this is me texting, the phone survived.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass Dec 22: read aloud in a dad voice; the oil
# check stays, output unchanged.
