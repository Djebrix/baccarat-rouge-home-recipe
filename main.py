"""Write a DIY Baccarat Rouge 540 home recipe to entry.txt.

Stdlib only, deterministic. The recipe is an original inspired-by blend
built from the public notes (saffron/jasmine top, amberwood/ambergris
heart, fir balsam/cedar/sugar cane/ambroxan/oakmoss base). Proportions
add up: 100 drops of concentrate (~5 mL) + 20 mL perfumer's alcohol
= 25 mL eau de parfum at 20%.
"""

import os

RECIPE = (
    "BACCARAT ROUGE 540 - HOME RECIPE (inspired-by, not the commercial formula)\n"
    "You need: perfumer's alcohol, 30 mL amber bottle, pipettes. Buy from a "
    "perfumery supplier: saffron tincture, jasmine absolute, amberwood, "
    "ambergris accord, ambroxan, fir balsam, cedarwood, sugar-cane accord, "
    "oakmoss absolute.\n"
    "CONCENTRATE - 100 drops, blend base first: ambroxan 28, fir balsam 12, "
    "cedarwood 10, sugar-cane 8, oakmoss 4; heart: amberwood 18, ambergris "
    "accord 8; top: saffron tincture 6, jasmine absolute 6. Dissolve ambroxan in "
    "warm alcohol; rest concentrate 48 hours.\n"
    "DILUTE: add 20 mL perfumer's alcohol to the 5 mL concentrate for a 25 mL "
    "eau de parfum at 20%.\n"
    "MACERATE: cap, shake, rest 4-6 weeks in a cool dark place; shake daily the "
    "first week. Ready when the alcohol edge is gone and the drydown lasts for "
    "hours.\n"
    "WEAR & STORE: 2-3 sprays on pulse points. Patch-test first; oakmoss is a "
    "restricted allergen, so keep it low. Store upright away from heat and "
    "light; use within 12 months."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} outside 1-1000"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
