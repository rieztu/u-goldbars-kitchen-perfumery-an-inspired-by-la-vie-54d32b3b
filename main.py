#!/usr/bin/env python3
"""Print one short, original inspired-by perfume recipe.

The blend below is an original kitchen-table formula built only from
the publicly listed notes of La Vie Est Belle. It is not the
commercial formula and does not claim to reproduce it.
"""

import os

# (ingredient, grams, what it does in the blend)
TOP = [
    ("blackcurrant (cassis) fragrance oil", 0.18, "dark, jammy sparkle"),
    ("pear fragrance oil", 0.22, "fresh, juicy lift"),
]
HEART = [
    ("iris / orris accord, 10% dilution", 0.30, "soft powdery centre"),
    ("jasmine absolute, 10% dilution", 0.28, "warm white flowers"),
    ("orange blossom absolute, 10% dilution", 0.20, "bright floral glow"),
]
BASE = [
    ("praline accord (nutty gourmand accord)", 0.32, "sweet roasted depth"),
    ("vanillin, 10% in perfumer's alcohol", 0.30, "creamy sweetness"),
    ("patchouli essential oil", 0.12, "earthy anchor, use sparingly"),
    ("tonka bean absolute, 10% dilution", 0.18, "almond-like warmth"),
]
ALCOHOL = ("perfumer's alcohol (190-proof ethanol)", 7.90, "carrier")

STEPS = [
    "Put a small glass beaker on a 0.01 g kitchen scale and tare it.",
    "Add the base ingredients first, heaviest-feeling to lightest: "
    "praline, vanillin, tonka, then patchouli. Swirl gently.",
    "Stir in the heart next: iris, jasmine, then orange blossom.",
    "Add the top last so it stays bright: pear, then blackcurrant.",
    "Pour in the perfumer's alcohol, cap, and shake for 20 seconds.",
    "Transfer to a clean 10 ml glass spray bottle and label it with "
    "the date and every ingredient.",
    "Macerate: rest it capped in a dark cupboard for 14 days, "
    "shaking gently once a day for the first week. Smell it on a "
    "paper strip on day 1, day 7 and day 14; the sharp alcohol edge "
    "fades and the praline-vanilla base rounds out.",
    "Wear 1-2 sprays to start. This style is sweet and noticeable, "
    "so a little goes a long way.",
]


def section(title, rows):
    lines = [title]
    for name, grams, role in rows:
        lines.append(f"  {grams:5.2f} g  {name} - {role}")
    lines.append(f"  subtotal: {sum(g for _, g, _ in rows):.2f} g")
    return lines


def build_recipe():
    concentrate = sum(g for _, g, _ in TOP + HEART + BASE)
    total = concentrate + ALCOHOL[1]
    lines = [
        "LA VIE, LIGHTLY - a kitchen-table perfume inspired by",
        "La Vie Est Belle, from its public notes only: blackcurrant",
        "and pear on top; iris, jasmine and orange blossom in the",
        "heart; praline, vanilla, patchouli and tonka in the base.",
        "An original inspired-by formula, not the commercial recipe.",
        "",
        f"Yield: one {total:.2f} g trial bottle (about 10 ml),",
        f"with {concentrate:.2f} g of scent ingredients in alcohol.",
        "You need: a 0.01 g scale, a small glass beaker, pipettes,",
        "and a 10 ml glass spray bottle. Buy the absolutes already",
        "diluted to 10% from a DIY perfumery supplier so a beginner",
        "can weigh them accurately.",
        "",
    ]
    lines += section("TOP NOTES", TOP)
    lines += section("HEART NOTES", HEART)
    lines += section("BASE NOTES", BASE)
    lines += section("TO DILUTE", [ALCOHOL])
    lines += ["", "MIXING AND MACERATION"]
    lines += [f"{i}. {step}" for i, step in enumerate(STEPS, 1)]
    lines += [
        "",
        "Next batch, change one thing only: too sweet, cut praline",
        "to 0.24 g and add the 0.08 g back as alcohol; too powdery,",
        "cut iris to 0.22 g the same way. To scale up, multiply",
        "every gram amount by the same number.",
    ]
    lines += [
        "",
        "Safety: patch-test one spray on your inner elbow and wait",
        "24 hours before wearing it properly; do not use it if your",
        "skin itches or reddens.",
        "",
    ]
    return "\n".join(lines)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_recipe())


if __name__ == "__main__":
    main()
