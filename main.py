#!/usr/bin/env python3
"""Write the Midnight Pantry Rescue recipe card to /output/entry.txt."""

import os

CARD = """Sardine-Lemon Spaghetti, Crunchy Crumbs
Serves 1 | 15 minutes

Ingredients
- 100g spaghetti
- 1 tin sardines in oil, 120g, drained (keep oil)
- 40g breadcrumbs (1/2 cup)
- 80g frozen peas (1/2 cup)
- 2 garlic cloves, thinly sliced
- 1/2 tsp chilli flakes
- 1 tbsp capers, drained
- 1 lemon: zest + 2 tbsp juice
- 1/2 tsp black pepper, cracked
- Salt: 1 tsp for pasta water + 1/4 tsp to finish

Method
1. Boil pasta in salted water 9 min; peas in for last 2 min. Reserve 1/2 cup pasta water, drain.
2. Medium heat: warm sardine oil, toast crumbs 3-4 min until deep gold. Tip onto a plate.
3. Same pan, low-medium: garlic 1 min, then chilli, capers, sardines in chunky flakes; warm 2 min.
4. Add pasta, peas, 1/4 cup pasta water; toss 1 min, glossy. Off heat: lemon zest + juice, pepper, finishing salt.
5. Twirl into a warm bowl, shower with crumbs, eat now.

Pro tip: Crumbs on at the table only - steam kills crunch.
"""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CARD)


if __name__ == "__main__":
    main()
