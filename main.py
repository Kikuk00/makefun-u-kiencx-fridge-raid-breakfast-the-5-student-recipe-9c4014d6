"""Fridge Raid Breakfast entry: write one complete recipe to /output/entry.txt."""

import os

RECIPE = """The 10-Minute Fridge-Raid Cheesy Egg Toastie
Serves 1 - 10 minutes - 1 pan - about 28 g protein per serving

Ingredients
- 2 eggs
- 2 slices bread
- 30 g grated cheese (cheddar or any melting cheese)
- A handful of frozen peas or spinach (about 60 g)
- 2 tbsp Greek yogurt
- 1 tsp butter or oil
- Salt, pepper and a pinch of chilli flakes

Steps
1. Heat the butter in a pan over medium heat and tip in the frozen veg; cook 2 minutes until soft and any water has gone.
2. Crack the eggs into a mug, beat with a fork and a pinch of salt and pepper, pour into the pan and stir gently until just set, about 2 minutes.
3. Push the eggs to one side and toast both bread slices in the same pan, 1 minute a side.
4. Pile the eggs onto the toast, scatter the cheese over so it melts, then add a spoonful of yogurt and the chilli flakes.
5. Eat straight away, while the cheese is still gooey.

Swap: any frozen veg works - peas, spinach, sweetcorn or mixed veg.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
