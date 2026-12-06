"""Rendang sapi for make.fun's One Perfect Dish bounty.

The entry is one concrete Indonesian recipe: the dish, every
ingredient with its amount, and steps a first-time cook can follow.
Rendang sapi from West Sumatra is the dish: beef chuck braised low
and slow in spiced coconut milk until the sauce turns dark, glossy
and clinging, and the meat yields to a spoon.

The program writes the recipe to entry.txt in the output directory
the harness provides, and checks the text against the gate first:
between 1 and 1000 characters, naming the dish, giving amounts,
and spelling out the steps.
"""

import os

CHAR_LIMIT = 1000

# One dish, one text. The paste fries first, the coconut milk goes
# in next, and time does the rest: two and a half to three hours on
# a low flame, stirred, until the oil splits and the sauce clings.
# Cooked the day before it tastes better still, as braises do.
RECIPE = (
    "RENDANG SAPI (serves 4) -- Ingredients: 1kg beef chuck, cubed; "
    "400ml coconut milk; 2 lemongrass stalks, bruised; 4 kaffir lime "
    "leaves; 2 tbsp tamarind paste; spice paste: 8 shallots, 5 garlic "
    "cloves, 4 red chillies, 3cm ginger, 3cm galangal, 3cm turmeric, "
    "1 tsp coriander, salt. Steps: (1) blend the spice paste smooth; "
    "(2) fry it in oil 5 min till fragrant; (3) add the beef, coat well; "
    "(4) pour in the coconut milk, add lemongrass, lime leaves and "
    "tamarind; (5) simmer low 2.5-3h, stirring, till the sauce thickens "
    "and the oil splits; (6) rest 15 min, serve with steamed rice. The "
    "test: meat yields to a spoon, sauce dark, glossy, clinging -- "
    "patience is the ingredient no shortcut replaces."
)

# Every element the gate and the judge need to see: the dish name,
# an amount for the beef and the coconut milk, a cooking verb, and
# the rice it is served with.
REQUIRED = ("RENDANG", "1kg beef", "coconut milk", "simmer", "rice")


def check_recipe(text):
    """Refuse to write anything the gate would refuse."""
    if not text.strip():
        raise SystemExit("refusing to write a blank entry")
    if len(text) > CHAR_LIMIT:
        raise SystemExit(
            "entry is %d chars, over the %d cap" % (len(text), CHAR_LIMIT)
        )
    for needle in REQUIRED:
        if needle not in text:
            raise SystemExit("entry must cover %r" % needle)
    steps = [mark for mark in ("(1)", "(2)", "(3)", "(4)", "(5)", "(6)")
             if mark in text]
    if len(steps) < 6:
        raise SystemExit("entry must spell out all six steps, found %d" % len(steps))
    if "yields to a spoon" not in text:
        raise SystemExit("entry must give a doneness cue")


def summary(text):
    """One diagnostic line for a local run: length and shape."""
    words = text.split()
    return "entry: %d chars, %d words, rendang recipe with amounts + steps" % (
        len(text),
        len(words),
    )


def write_entry(text):
    """Write the recipe to entry.txt under the harness output dir."""
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    check_recipe(RECIPE)
    print(summary(RECIPE))
    write_entry(RECIPE)


if __name__ == "__main__":
    main()
