import os

PITCH = (
    "One kilo of pizza, 148 grams of protein, zero compromise. "
    "Start with a two-ingredient dough \u2014 300 g bread flour kneaded with "
    "200 g Greek yogurt \u2014 rolled thin, no yeast, no waiting. "
    "Spread 150 g passata, then 150 g mozzarella and 50 g parmesan for that "
    "golden, stretchy pull. Top with 150 g sliced chicken breast, bake "
    "12 minutes at 220\u00b0C in your home oven, and slice into eight \u2014 "
    "about 18 g of protein in every slice. "
    "Crisp crust, bubbling cheese, real chicken in every bite \u2014 a full "
    "kilo that eats like a treat and fuels like a gym meal. Bake it tonight."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = PITCH.strip()
    assert 1 <= len(text) <= 600, "entry must be 1-600 characters, got %d" % len(text)
    assert text.strip(), "entry must not be only whitespace"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
