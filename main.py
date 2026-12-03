#!/usr/bin/env python3
import os

ENTRY = """Fridge-Raid Protein Scramble Toast

Serves 1 | 10 minutes | ~32g protein

Ingredients:
- 2 eggs
- 100g Greek yogurt
- 1 thick slice bread (~40g)
- 60g frozen peas or mixed veg
- 20g grated cheese
- 1 tsp oil or butter
- Salt, pepper, smoked paprika, chilli flakes
- Optional: 1 tsp hot sauce

Steps:
1. Toast bread. Cover frozen veg in a mug with boiling kettle water, wait 2 mins, drain.
2. Whisk eggs, yogurt, salt, pepper and paprika until smooth.
3. Heat oil in one pan on medium. Fry veg 1 min.
4. Add egg mix. Stir gently 2-3 mins until just set but soft. Take off heat.
5. Pile onto toast, top with cheese to melt, finish with chilli flakes and hot sauce.

Protein: eggs ~12g + yogurt ~10g + cheese ~5g + bread ~4g + veg ~1g = ~32g per serving.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
