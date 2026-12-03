"""Fridge-Raid Golden Eggy Bread.

Writes one complete 10-minute, high-protein student breakfast recipe
to /output/entry.txt for the make.fun "Fridge Raid Breakfast" bounty.

The recipe is a fixed, hand-written text: no input is read, no network
is used, and every run writes exactly the same bytes.
"""

import os

RECIPE = """Fridge-Raid Golden Eggy Bread

One pan, ten minutes, and whatever is left in the fridge: golden eggy bread, wilted spinach, melty cheese, and a cool spoonful of yogurt.

Ingredients (1 serving)
- 2 eggs
- 2 slices bread (any kind; stale is fine)
- A handful of frozen spinach (about 60 g)
- 25 g cheddar, grated
- 2 tbsp Greek yogurt
- 1 tsp butter or oil
- Salt, pepper and a pinch of chilli flakes

Method
1. Whisk the eggs in a bowl with a pinch of salt and pepper.
2. Melt the butter in a pan over medium heat. Dip each slice of bread in the egg, then fry for 2 minutes a side until golden.
3. Push the bread to one side. Tip in the spinach and cook for 2 minutes until wilted, with a pinch of salt and chilli.
4. Spoon the spinach over the bread, scatter the cheese on top and cover the pan for 1 minute so it melts.
5. Slide onto a plate with the yogurt on the side. Eat while the cheese is stretchy.

Protein: about 28 g per serving. Time: 10 minutes. One pan, one hob.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
