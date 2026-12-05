import os
# Glossy centre, lemon crème, crisp rye crumbs.

TEXT = """Smoked Trout, Lemon Crème and Rye-Crumb Omelette
Whisk 3 eggs, 1 tbsp milk, 1/4 tsp salt and 4 grinds pepper 30 seconds, until no white streaks remain. Stir 2 tbsp crème fraîche, 1 tsp lemon juice, 1 tsp chopped dill and a pinch of salt. Flake 60g smoked trout; drain 1 tbsp pickled shallot.
Heat a 20cm nonstick pan on medium-low 1 minute. Melt 2 tsp butter until foaming, not brown. Add eggs; stir in figure-eights, shaking the pan, 20 seconds. Stop, lift edges so wet egg runs underneath. At 60-90 seconds, top glossy and just wet, scatter trout and shallot over one half. Fold, cook 20 seconds, slide onto a warm plate, rest 1 minute. Spoon on lemon crème; finish with 1 tbsp toasted rye crumbs and dill.
Variations: 1) 60g squeezed chopped kimchi plus 30g cheddar, finished with 1/2 tsp sesame oil. 2) 100g mushrooms fried 4 minutes in the butter, 30g Gruyère, 1/2 tsp thyme.
Tips: low heat; pull while glossy, carryover finishes the centre; warm plate keeps it tender, never rubbery."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
