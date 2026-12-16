"""Write a three-ingredient 2 A.M. snack recipe to entry.txt."""

from pathlib import Path

RECIPE = """Midnight Ramen Carbonara

Three ingredients:
1 pack instant ramen (85 g), seasoning included
1 egg
2 slices processed cheese

Boil the noodles in 350 ml water for 2 minutes, until just springy.
Keep about 3 spoonfuls of the hot broth and drain the rest. Stir in
the seasoning, crack in the egg, and stir fast for 30 seconds so it
turns silky instead of scrambling. Off the heat, tear the cheese over
the top, cover for 1 minute, then stir into a salty, glossy sauce
that clings to every strand. Eat from the pot in the fridge light."""


def main() -> None:
    if not 1 <= len(RECIPE) <= 600:
        raise ValueError(f"recipe must be 1-600 characters, got {len(RECIPE)}")
    if not RECIPE.strip():
        raise ValueError("recipe must not be only whitespace")

    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(RECIPE, encoding="utf-8")
        except OSError:
            continue
        print(f"wrote {len(RECIPE)} characters to {target}")
        return
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
