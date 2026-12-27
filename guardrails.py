# Safety rules written in CODE, so no prompt can skip them
from data import ALLERGENS

def clean_allergen(word):
    w = word.strip().lower().replace(" ", "_").replace("-", "_")
    for guess in (w, w.rstrip("s")):
        if guess in ALLERGENS:
            return guess
    raise ValueError(f"cannot verify allergen '{word}', known: {sorted(ALLERGENS)}")

def problem(user, dish):
    """Return why this dish is unsafe for this user, or None if it is safe."""
    diet, kind = user["diet"], dish["veg_type"]
    if diet == "veg" and kind != "veg": return "not vegetarian"
    if diet == "jain" and not (kind == "veg" and dish["jain_friendly"]): return "not Jain friendly"
    if diet == "eggetarian" and kind == "nonveg": return "contains meat"
    for a in user["allergens"]:
        if a in dish["allergens"] or (a == "egg" and kind == "egg"):
            return f"contains {a}"
    return None
