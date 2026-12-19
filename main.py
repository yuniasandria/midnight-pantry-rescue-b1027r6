#!/usr/bin/env python3
"""Midnight Pantry Rescue recipe card: writes one 947-char entry text."""
import os

TEXT = """Midnight Chickpea-Coconut Curry, Lemon Couscous
Serves 1 hungry · 15 min · one pan + one bowl
Core ratio: 2 tsp curry powder : 1 tbsp tomato paste : 200 ml coconut milk.
Need: 1 tbsp oil; 400 g chickpeas, drained; 200 ml coconut milk; 80 g frozen peas; 1/2 tsp each garlic powder, chilli flakes, fine salt; 75 g couscous; 95 ml boiling water; 1 tbsp lemon juice (or 2 tsp vinegar).
1. Couscous + boiling water + pinch of salt in a bowl; cover 5 min. (75:95 = separate grains, not porridge.)
2. Medium heat: oil, curry powder, tomato paste, garlic, chilli; fry 30 sec until brick-red. Blooming is the flavour.
3. Chickpeas + coconut milk in; simmer 6 min. Mash 1/4 of chickpeas against the pan: sauce thickens, no flour/cream.
4. Peas + rest of salt; 2 min more. Off heat, stir in lemon.
5. Fork-fluff couscous, spoon curry over.
Pro tip: flat? Add acid before salt. 1 tsp more lemon lifts coconut fat faster than seasoning; never boil after lemon."""


def targets():
    paths = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        paths.append(os.path.join(out_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if entry_out.endswith(".txt"):
            paths.append(entry_out)
        else:
            paths.append(os.path.join(entry_out, "entry.txt"))
    paths.append(os.path.join(os.getcwd(), "entry.txt"))
    # Dedupe by normalized absolute path so aliases of the same
    # destination (relative vs absolute, "./" segments, duplicate
    # MAKEFUN_OUTPUT_DIR / ENTRY_OUT) are written only once.
    seen, unique = set(), []
    for p in paths:
        key = os.path.normpath(os.path.abspath(p))
        if key not in seen:
            seen.add(key)
            unique.append(key)
    return unique


def main():
    for path in targets():
        try:
            parent = os.path.dirname(os.path.abspath(path))
            os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(TEXT)
        except Exception:
            pass


if __name__ == "__main__":
    main()
