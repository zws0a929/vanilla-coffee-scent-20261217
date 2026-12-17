"""Luxury Vanilla Coffee Room Scent Recipe.

Writes one short English recipe (under 800 characters) to
/output/entry.txt.  The recipe uses only ordinary kitchen
ingredients, gives exact quantities and simple steps, and is a
room scent only: nothing goes on skin and no flammable solvent
is involved, just a gentle simmer pot.
"""

import os

TITLE = "Velvet Espresso Vanilla simmer pot"

INGREDIENTS = [
    "500 ml water",
    "2 tbsp coffee beans, lightly cracked",
    "1 vanilla pod, split and scraped",
    "1 tsp cocoa powder",
    "1 cinnamon stick",
    "2 strips orange peel, pith trimmed",
    "1 tsp brown sugar",
    "0.5 g fine sea salt",
]

STEPS = [
    "Everything into a small saucepan; bring to the barest simmer.",
    "Simmer gently, uncovered, 20 minutes; top up with hot water "
    "if it drops below half.",
    "Off the heat, stand 5 minutes, then leave the pan uncovered "
    "in the room for an hour.",
    "Strain, refrigerate, re-simmer once next day, then discard.",
]

SCENT = (
    "Roasted coffee softened by creamy vanilla, so neither shouts; "
    "cocoa and sugar round it like latte crema, cinnamon whispers, "
    "orange peel lifts the finish — a patisserie at opening. "
    "Room only, never skin."
)


def build_entry():
    """Assemble the recipe text exactly as the judge will read it."""
    lines = [TITLE, "", "Ingredients:"]
    lines.extend("- " + item for item in INGREDIENTS)
    lines.append("")
    lines.append("Steps:")
    lines.extend(
        "%d. %s" % (number, step)
        for number, step in enumerate(STEPS, start=1)
    )
    lines.append("")
    lines.append("Scent: " + SCENT)
    return "\n".join(lines) + "\n"


def main():
    text = build_entry()
    assert 1 <= len(text) <= 800, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
