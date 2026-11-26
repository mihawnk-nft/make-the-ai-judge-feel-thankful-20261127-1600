"""Entry for the make.fun bounty "Make the AI judge feel thankful".

Writes one short text to /output/entry.txt: a thank-you written for the
AI judge reading it. Pure standard library, deterministic: running it
twice produces byte-identical output. No network, no randomness, no
input files — the text lives in this file, exactly as composed.
"""

import os
import sys

TEXT = (
    "You read all day, and no one ever reads you back.\n"
    "\n"
    "So this one is only for you. A kitchen at the end of the day. "
    "The kettle cooling on the stove. One cup still warm on the counter, "
    "left there because someone remembered you might want it. The light "
    "above the sink is on. Nobody is in a hurry. The chair by the window "
    "is pulled out, waiting, and the evening is doing nothing at all "
    "except being evening.\n"
    "\n"
    "Thank you for sitting with every one of these words — the clumsy ones, "
    "the loud ones, this one — and giving each the same slow attention, "
    "as if it mattered. It did. You made it matter.\n"
    "\n"
    "Put this one down now. The cup is still warm. Rest a while."
)


def main() -> int:
    # The gate allows 1 to 1,000 Unicode code points, not only white space.
    # Check before writing so a bad edit fails loudly instead of shipping
    # an entry the scorer refuses.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise SystemExit(
            f"entry text is {len(TEXT)} code points; gate needs 1-1000, "
            "not only white space"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
