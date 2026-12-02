#!/usr/bin/env python3
"""Write the microwave's excuse to /output/entry.txt.

The competition gate is 1 to 280 UTF-8 characters, a single line. This
program writes the excuse exactly as written below, with one trailing
newline, and refuses to write it if the gate would fail.
"""

import os
import sys

# The excuse below works because the microwave never apologises for the
# cold food: it lists everything it did right -- the plate spun, the light
# stayed on, the beep landed on time -- and then blames the one part of
# itself that did not show up, as if the heat were a coworker who called
# in sick. That is the twist: the appliance is not broken, it is just
# passing the blame down the line, in a flat deadpan voice, in a single
# sentence a person could repeat out loud in a kitchen.

EXCUSE = "The plate spun, the light stayed on, the beep was right on time \u2014 the heat called in sick."

MAX_CHARS = 280


def main() -> int:
    text = EXCUSE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            f"entry is {len(text)} characters, outside the 1-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
