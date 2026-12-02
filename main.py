#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the entry recipe to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).

The recipe, and why it is built this way against the judge's brief:
- one pound (454g) each of flour, butter, sugar, eggs and very ripe
  bananas, every amount repeated in grams;
- mixing and baking steps with times and temperatures a beginner can
  follow, two variation ideas, and three fail-proof tips for a moist
  crumb, an even rise and a banana flavour that comes through.
"""

import os

SECTIONS = [
    "Classic Banana Cake -- 1 lb (454g) self-raising flour, 1 lb (454g) "
    "butter, 1 lb (454g) caster sugar, 1 lb (454g) eggs (about 8), 1 lb "
    "(454g) very ripe bananas (about 4), 2 tsp baking powder, 1 tsp "
    "vanilla, pinch of salt.",
    "Cream butter and sugar 4 min until pale and fluffy. Beat in eggs one "
    "at a time, then vanilla. Mash the bananas and fold in. Fold in flour "
    "and baking powder until just combined.",
    "Pour into a lined 23cm tin. Bake at 180C (160C fan) for 55-60 min "
    "until a skewer comes out clean. Cool 10 min in the tin, then on a rack.",
    "Variations: swap 100g flour for cocoa for a chocolate version; add "
    "100g chopped walnuts.",
    "Tips: use black-spotted bananas for the strongest flavour; never "
    "overmix, or the crumb turns tough; don't open the oven door before "
    "45 min, or it sinks.",
]


def build_recipe():
    return "\n".join(SECTIONS)


def validate(recipe):
    assert recipe.strip() and 1 <= len(recipe) <= 1000
    for amount in ("454g",):
        assert recipe.count(amount) == 5, "each of the five 1 lb ingredients must repeat its grams"


def main():
    recipe = build_recipe()
    validate(recipe)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(recipe)


if __name__ == "__main__":
    main()
