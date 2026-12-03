import os

TEXT = """Golden Chive-Gruyere Omelette (1 serving): buttery, fluffy, custardy.
3 large eggs, 1 tbsp cream, 1/4 tsp fine salt, black pepper, 10g butter, 30g grated Gruyere, 1 tbsp chives, pinch lemon zest.
1. Whisk eggs, cream, salt, pepper 20 sec, just until no white streaks.
2. Heat 20cm nonstick pan medium-low 1 min. Add butter; when foaming, not browning, pour in eggs.
3. Stir in small circles 25 sec, making soft curds. Shake level; cook untouched 30 sec until edges set, centre glossy-wet.
4. Scatter cheese, chives, zest. Fold, slide onto warm plate, rest 1 min: residual heat finishes it silky, never rubbery.
Variations: 1) Miso-corn: 1 tsp white miso whisked into eggs; 50g sweetcorn, 1 sliced spring onion before folding. 2) Kimchi-cheese: 40g chopped kimchi squeezed dry, 30g mozzarella for Gruyere, drizzle 1 tsp gochujang + 1 tsp water.
Tips: 1) Low heat keeps it golden, not brown/tough. 2) Pull glossy-wet; carryover cooks the rest. 3) Room-temperature cheese avoids extra pan time."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
