"""Donut duel recipe.

Cardamom-orange brioche donuts: enriched dough ratios that actually
fry light (500g flour, 215ml milk, 2 eggs, 60g butter), timed
proofs, a stated oil temperature, and a glaze measured as precisely
as the dough. Gate: at most 1000 characters.
"""

import os

ENTRY = (
    "Cardamom-Orange Brioche Donuts (12)\n"
    "Dough: 500g bread flour, 55g sugar, 7g instant yeast, 8g fine "
    "salt, 1 tsp ground cardamom, zest of 1 orange, 215ml milk at "
    "35C, 2 eggs, 60g soft butter.\n"
    "1. Mix everything except butter; knead 5 min. Add butter in "
    "3 pieces; knead 6-8 min until smooth and stretchy.\n"
    "2. Cover; proof 60-75 min, until doubled.\n"
    "3. Roll 1.2cm thick on floured bench; cut 8cm rings, 3cm "
    "holes. Proof on floured parchment 25-30 min, until puffy.\n"
    "4. Heat 1 litre neutral oil to 175C in a heavy pot. Fry 3-4 "
    "at a time on their parchment for 10 seconds, then peel it off; "
    "90 seconds per side until deep golden, letting oil return to "
    "175C between batches. Drain on a rack 2 min.\n"
    "Glaze: whisk 200g icing sugar, 35ml orange juice, 1/4 tsp "
    "cardamom, pinch of salt until it ribbons. Dip warm donuts "
    "once, twist, let set 10 min. Eat within 4 hours; re-roll "
    "scraps once only, or they toughen."
)


def main() -> None:
    # Self-check: complete recipe inside the 1000 character gate.
    assert 1 <= len(ENTRY) <= 1000
    assert "175C" in ENTRY and "Glaze:" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
