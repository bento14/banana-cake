#!/usr/bin/env python3
"""Banana cake v2 — saves the finished one-pound recipe to a file.

The recipe is held as six labelled chunks in a dict, keyed by where
each chunk belongs in the final line. The chunks are written out of
order below on purpose: the renderer sorts them by key, so the order
in the source does not decide the order on the page.

The program joins the chunks into one line, checks the result against
the competition limits (at most 1000 characters, all five 454g
quantities present, not empty), and writes it as entry.txt into the
folder named by MAKEFUN_OUTPUT_DIR, or /output when that is unset.
It prints nothing.
"""

import os

OUT_ENV = "MAKEFUN_OUTPUT_DIR"
FALLBACK_DIR = "/output"
OUT_NAME = "entry.txt"
LIMIT = 1000
GRAM = "454g"

CHUNKS = {
    3: (
        "Bake 55-60 min until deep gold and a skewer comes out "
        "clean; cool 10 min in the tin, then on a rack."
    ),
    0: (
        "Classic Banana Cake \u2014 1 lb (454g) self-raising "
        "flour, 1 lb (454g) butter, 1 lb (454g) caster sugar, 1 lb "
        "(454g) eggs (about 8), 1 lb (454g) very ripe black-spotted "
        "bananas (about 4), 2 tsp baking powder, 1 tsp vanilla, "
        "pinch of salt."
    ),
    5: (
        "Tips: black-spotted bananas give the strongest flavour; "
        "never overmix or the crumb turns tough; don't open the oven "
        "before 45 min or it sinks."
    ),
    1: "Heat the oven to 180C (160C fan) and line a 23cm tin.",
    4: (
        "Variations: swap 100g flour for cocoa plus a pinch of "
        "cinnamon for a chocolate version; spread with cream-cheese "
        "frosting."
    ),
    2: (
        "1 Cream butter and sugar for 4 min until pale and fluffy. "
        "2 Beat in the eggs one at a time, then the vanilla. "
        "3 Mash the bananas until almost smooth and fold in. "
        "4 Fold in the flour and baking powder until just combined "
        "\u2014 a few streaks are fine."
    ),
}


def render_recipe():
    ordered = [CHUNKS[key] for key in sorted(CHUNKS)]
    return " ".join(ordered)


def validate_recipe(recipe):
    if not recipe.strip():
        raise ValueError("empty recipe")
    if len(recipe) > LIMIT:
        raise ValueError("recipe is over 1000 characters")
    if recipe.count(GRAM) != 5:
        raise ValueError("not all five 454g amounts are present")


def save_recipe(recipe):
    folder = os.environ.get(OUT_ENV) or FALLBACK_DIR
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, OUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(recipe + "\n")


def main():
    recipe = render_recipe()
    validate_recipe(recipe)
    save_recipe(recipe)


if __name__ == "__main__":
    main()
