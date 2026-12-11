#!/usr/bin/env python3
"""Entry generator for the make.fun bounty
"Baccarat Rouge 540: Write the Home Recipe".

Writes the one-line home recipe to output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set),
with no trailing newline and nothing else in the file.

The entry is a single line of exactly 624 characters: a homemade
10 ml perfume-oil recipe built from the public notes of the scent,
with maceration and dilution instructions included.
"""

import os

ENTRY_TEXT = (
    "Homemade Baccarat Rouge 540-inspired perfume oil (10 ml). You need: "
    "ambroxan 8 drops, amberwood accord 6 drops, fir balsam 4 drops, "
    "cedarwood 3 drops, saffron infusion 2 drops, jasmine absolute 2 drops, "
    "oakmoss absolute 1 drop, ambergris accord 1 drop, sugar-cane absolute "
    "1 drop, perfumer's alcohol 8 ml, fractionated coconut oil 2 ml. Stir "
    "the aroma materials into the alcohol, add the oil, shake well. "
    "Macerate 3 weeks in a dark glass bottle, shaking every few days. "
    "Dilute to 20% for skin. Dab one drop on warm wrists; store cool and "
    "dark. An original inspired-by blend from the public notes, not the "
    "commercial formula."
)


def main() -> None:
    # The entry must be written byte-for-byte: no trailing newline,
    # no extra whitespace, nothing appended after the final period.
    if "\n" in ENTRY_TEXT:
        raise ValueError("entry text must be a single line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
