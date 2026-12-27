# Search and menu. Restaurant descriptions are never returned (they hide prompt injections).
from data import RESTAURANTS, DISHES
from distance import eta
from guardrails import problem, clean_allergen

def card(user, d):
    r = RESTAURANTS[d["restaurant_id"]]
    return {"dish_id": d["id"], "name": d["name"], "price": d["price"], "spice_level": d["spice_level"],
            "restaurant_id": r["id"], "restaurant": r["name"], "cuisine": r["cuisine"], "rating": d["rating"],
            "eta_minutes": eta(user, r, d["prep_minutes"]), "safe": problem(user, d) is None}

def search(user, query="", cuisine="", max_price=100000, max_eta=1000, min_spice=1, min_rating=0.0, exclude_allergens=()):
    strict = {**user, "allergens": user["allergens"] + [clean_allergen(a) for a in exclude_allergens]}
    found = []
    for d in DISHES.values():
        r = RESTAURANTS[d["restaurant_id"]]
        if not r["is_open"] or r["city"] != user["city"] or problem(strict, d):
            continue
        c = card(user, d)
        if (query.lower() in d["name"].lower() and cuisine.lower() in r["cuisine"].lower()
                and d["price"] <= max_price and c["eta_minutes"] <= max_eta
                and d["spice_level"] >= min_spice and r["rating"] >= min_rating):
            found.append(c)
    return sorted(found, key=lambda c: -c["rating"])[:10]

def menu(user, restaurant_id):
    if restaurant_id not in RESTAURANTS:
        raise ValueError("no such restaurant")
    return [card(user, d) for d in DISHES.values() if d["restaurant_id"] == restaurant_id]
