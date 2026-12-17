"""Midnight Pantry Rescue entry: writes the recipe card to /output/entry.txt."""
import os
from pathlib import Path

CARD = 'Sardine-Lemon Spaghetti, Crunchy Crumbs\nServes 1 | 12 min | 1 pot + 1 pan\nIngredients:\n100g spaghetti; 1 tsp salt / 1L water\n1 x 120g tin sardines in olive oil\n3 tbsp breadcrumbs; 60g frozen peas\n1 garlic clove, sliced; 1/2 tsp chilli flakes\n1 tbsp capers, drained; zest + juice of 1/2 lemon; 1/2 tsp black pepper\nMethod:\n1. Cook spaghetti 1 min under packet time; peas in for last 2 min. Save a mug of pasta water, drain.\n2. Meanwhile fry crumbs in the sardine oil, medium heat, 2-3 min, stirring, till deep gold. Plate them.\n3. Same pan on low: garlic, chilli, capers, 1 min, fragrant not brown. Add sardines, big chunks.\n4. Add pasta/peas + 80ml pasta water; toss on medium 1 min till glossy (1 tbsp more if dry). Off heat: lemon zest, juice, pepper (no extra salt).\n5. Top with crumbs; eat now.\nPro tip: crumbs last, on top, never tossed in — fried in sardine oil they soak up richness yet stay crisp over soft, lemony pasta.'


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
