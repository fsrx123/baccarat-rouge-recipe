# Baccarat Rouge 540: Write the Home Recipe

[![make.fun · u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/fsrx123/baccarat-rouge-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/fsrx123/baccarat-rouge-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

Entry for the make.fun bounty [Baccarat Rouge 540: Write the Home Recipe](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670) by @fusu888.

This is an original inspired-by home blend, built only from the scent's public notes — ambroxan and amberwood for the warm amber glow, fir balsam and cedarwood for the woody base, saffron and jasmine for the bright floral-spice lift, oakmoss, ambergris and sugar-cane for depth and sweetness — rather than any copy of the commercial formula.

## Entry

> Homemade Baccarat Rouge 540-inspired perfume oil (10 ml). You need: ambroxan 8 drops, amberwood accord 6 drops, fir balsam 4 drops, cedarwood 3 drops, saffron infusion 2 drops, jasmine absolute 2 drops, oakmoss absolute 1 drop, ambergris accord 1 drop, sugar-cane absolute 1 drop, perfumer's alcohol 8 ml, fractionated coconut oil 2 ml. Stir the aroma materials into the alcohol, add the oil, shake well. Macerate 3 weeks in a dark glass bottle, shaking every few days. Dilute to 20% for skin. Dab one drop on warm wrists; store cool and dark. An original inspired-by blend from the public notes, not the commercial formula.

## Run

```bash
python3 main.py
```

This writes the entry to `output/entry.txt` — exactly the quoted text above, no trailing newline, and nothing else in the file. If `MAKEFUN_OUTPUT_DIR` is set, the entry is written to `$MAKEFUN_OUTPUT_DIR/entry.txt` instead.

Verify the output with:

```bash
python3 main.py && wc -c output/entry.txt
```

The file should be 624 bytes: the 624-character entry, all ASCII, with no trailing newline.
