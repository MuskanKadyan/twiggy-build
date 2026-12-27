# Cart. The WHOLE cart is checked again every time.
import json
from db import run
from data import RESTAURANTS, DISHES
from distance import eta
from guardrails import problem

def items_of(user):
    rows = run("SELECT items FROM carts WHERE user_id=?", (user["id"],))[0]
    return json.loads(rows[0]["items"]) if rows else {}

def check(user, items):
    lines, total, prep, shop = [], 0, 0, None
    for dish_id, qty in items.items():
        d = DISHES.get(dish_id)
        if not d: raise ValueError("no such dish")
        r = RESTAURANTS[d["restaurant_id"]]
        if not r["is_open"]: raise ValueError("restaurant is closed")
        if r["city"] != user["city"]: raise ValueError("restaurant is in another city")
        if shop and shop["id"] != r["id"]: raise ValueError("one restaurant per cart")
        bad = problem(user, d)
        if bad: raise ValueError(f"{d['name']} blocked: {bad}")
        shop, total, prep = r, total + d["price"] * qty, max(prep, d["prep_minutes"])
        lines.append({"dish_id": dish_id, "name": d["name"], "quantity": qty, "price": d["price"]})
    return {"items": lines, "total": total, "restaurant": shop["name"] if shop else "",
            "eta_minutes": eta(user, shop, prep) if shop else 0, "over_budget": total > user["budget"]}

def add(user, dish_id, quantity=1, replace=False):
    items = items_of(user)
    qty = quantity if replace else items.get(dish_id, 0) + quantity
    if quantity < 0 or qty > 50: raise ValueError("quantity must be 0 to 50")
    if qty: items[dish_id] = qty
    else: items.pop(dish_id, None)
    view = check(user, items)      # save only if everything is safe
    run("REPLACE INTO carts VALUES(?,?)", (user["id"], json.dumps(items)))
    return view

def view(user):
    return check(user, items_of(user))
