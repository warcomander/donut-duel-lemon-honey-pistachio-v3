#!/usr/bin/env python3
"""Lemon-Cardamom Donuts, Honey Glaze and Pistachio — writes recipe to /output/entry.txt.

Donut Duel: Recipes Go Head to Head (make.fun).
Rebuilt from zero after round 2 (rank 2653/3660): every ingredient listed
with exact amount per section, sugar split explicit, glaze with same
precision as dough, no amount left for the cook to guess.
No dependencies, no network, no secrets.
Finisher revision: re-verified three clean runs before the final heat.
"""
import os

RECIPE = """Lemon-Cardamom Donuts, Honey Glaze and Pistachio (makes 12)
Dough: 500g bread flour, 190ml whole milk (40C), 7g instant yeast, 60g sugar, 60g unsalted butter (soft), 1 large egg, 8g fine salt, 1 tsp ground cardamom, zest of 1 lemon.
1. Whisk milk, yeast and 10g of the sugar; rest 10 min until foamy. 2. Add flour, remaining 50g sugar, egg, salt, cardamom and zest; knead 8 min, then knead in butter 5 min until smooth and elastic. 3. Cover; rise 60-90 min at 24-27C until doubled. 4. Roll 1.5cm thick on a floured surface; cut 12 rings (8cm cutter, 3cm hole); rest on a floured tray 30-40 min until puffy. 5. Heat vegetable oil 5cm deep to 175-180C; fry 2-3 at a time, 60-75 sec per side, until deep gold with a pale ring; drain on a rack 3 min.
Glaze: 180g icing sugar, 45ml lemon juice, 30g honey, 1/2 tsp ground cardamom, pinch of salt, 40g finely chopped pistachios. Whisk all but pistachios until smooth; dip warm donuts once, sprinkle pistachios at once, rest 10 min to set. Serve warm."""

assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
assert RECIPE.strip() != "", "recipe must not be only whitespace"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    assert os.path.getsize(entry_path) == len(RECIPE.encode("utf-8")) + 1
    print(RECIPE)


if __name__ == "__main__":
    main()
