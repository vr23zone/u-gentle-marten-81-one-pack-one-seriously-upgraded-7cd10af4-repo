"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes one complete recipe (a mini laksa built on a single pack of
chicken instant noodles) to /output/entry.txt. The text is the whole
entry: exact amounts, timed steps, two variations and three tips,
kept under the gate's 1000-character cap.
"""

import os

# The recipe, one list item per printed line. The first half: the
# title, the exact amounts for every component, and the first two
# cooking steps.
RECIPE_LINES = [
    "MINI LAKSA RAMEN (1 pack chicken instant noodles)",
    "Boost: 100 ml coconut milk, 1 tsp curry powder, 1 tsp lime juice, "
    "1/2 tsp sugar, 1 tsp fish sauce. Protein: 60 g prawns. Veg: 50 g "
    "bean sprouts, 1 bok choy, quartered. Egg: 1. Toppings: 1 tbsp "
    "crispy shallots, 1 tsp chilli oil, coriander.",
    "1. Boil egg 6.5 min; chill in cold water, peel, halve.",
    "2. Boil 400 ml water on high; add noodles + seasoning, 2 min.",
    "3. On medium, stir in coconut milk, curry powder, sugar, fish "
    "sauce; add prawns + bok choy, 2 min till pink.",
    "4. Off the heat: sprouts 30 sec, then lime juice. Serve topped "
    "with egg, shallots, chilli oil, coriander.",
    "Variations: 1) Veggie: 80 g tofu puffs not prawns, 1 tsp soy "
    "sauce not fish sauce. 2) Fiery: 1 tsp sambal with the curry "
    "powder, plus mint.",
    "Tips: 1) Cook noodles 1 min under pack time — they finish in "
    "the broth springy, never soggy. 2) Lime in off the heat only, "
    "or it turns harsh and splits the coconut milk. 3) Toppings dry "
    "and last, so the broth stays rich, not watery.",
]


def entry_text() -> str:
    """Return the full recipe text, lines joined, no trailing newline."""
    return "\n".join(RECIPE_LINES)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry_text())


if __name__ == "__main__":
    main()
