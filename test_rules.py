# Run: python test_rules.py
import os, tempfile
os.environ["DB_FILE"] = os.path.join(tempfile.mkdtemp(), "test.db")
import auth, cart, orders, search

def blocked(action):
    try: action()
    except ValueError: return True
    return False

user = auth.user_from_token(auth.sign_up("a@b.com", "password123", {"diet": "veg", "city": "Delhi", "allergens": ["peanuts"]}))
assert blocked(lambda: orders.place(user, "fake"))
dish = search.search(user)[0]
cart.add(user, dish["dish_id"])
p = orders.preview(user)
cart.add(user, dish["dish_id"])
assert blocked(lambda: orders.place(user, p["confirmation_id"]))      # cart changed
p = orders.preview(user)
assert orders.place(user, p["confirmation_id"])["status"] == "PLACED"
assert blocked(lambda: orders.place(user, p["confirmation_id"]))      # used already
print("ALL TESTS PASSED")
