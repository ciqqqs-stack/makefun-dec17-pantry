"""Emit the midnight pantry recipe card for the make.fun bounty.

The full recipe text lives in ENTRY below; running the script writes
it verbatim to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY = 'Midnight Pantry Rescue: Crispy Chickpea & Peanut Noodles (serves 1, 10 min)\n\nIngredients: 80g dry spaghetti or instant noodles; 120g canned chickpeas, drained; 1 tbsp peanut butter; 1 tbsp soy sauce; 1 tsp honey or sugar; 1 tsp vinegar or lime juice; 1 tsp chili oil; 2 tbsp hot noodle water; pinch of salt; optional frozen peas and sesame seeds.\n\nMethod: 1) Boil noodles in salted water until just tender; reserve 2 tbsp cooking water, then drain. 2) Meanwhile fry chickpeas in a dry hot pan 4-5 minutes, shaking often, until crisp and golden at the edges; salt lightly. 3) Whisk peanut butter, soy, honey, vinegar, chili oil and hot noodle water into a glossy sauce (ratio 3:3:1:1:1). 4) Toss hot noodles through sauce until every strand shines, then top with crispy chickpeas and sesame.\n\nPro tip: Add hot noodle water a spoon at a time — its starch turns peanut butter from claggy paste into a silky, clinging sauce.'


def main() -> None:
    """Write the recipe entry to entry.txt in the output folder."""
    assert 0 < len(ENTRY) < 2000, f"recipe length out of range: {len(ENTRY)}"
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.txt"
    destination.write_text(ENTRY, encoding="utf-8")
    assert destination.read_text(encoding="utf-8") == ENTRY
    print(f"wrote {destination} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
