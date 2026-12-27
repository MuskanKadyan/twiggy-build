# Preview -> place -> track -> cancel
import json, time, uuid
import config, cart
from db import run

STAGES = ["PLACED", "ACCEPTED", "PREPARING", "OUT_FOR_DELIVERY", "DELIVERED"]

def snapshot(user, v):
    return json.dumps([v["items"], v["total"], user["diet"], user["allergens"]])

def preview(user):
    v = cart.view(user)
    if not v["items"]: raise ValueError("cart is empty")
    cid = str(uuid.uuid4())
    run("INSERT INTO confirmations VALUES(?,?,?,?)", (cid, user["id"], snapshot(user, v), time.time() + config.CONFIRM_SECONDS))
    return {**v, "confirmation_id": cid, "needs_extra_confirmation": v["total"] > config.LARGE_ORDER}

def place(user, confirmation_id, confirm_large=False):
    rows = run("SELECT * FROM confirmations WHERE id=? AND user_id=?", (confirmation_id, user["id"]))[0]
    if not rows or rows[0]["expires"] < time.time(): raise ValueError("invalid or expired confirmation id")
    v = cart.view(user)
    if snapshot(user, v) != rows[0]["snapshot"]: raise ValueError("cart changed, preview again")
    if v["total"] > config.LARGE_ORDER and not confirm_large:
        raise ValueError(f"total is Rs {v['total']}, ask the user again")
    if run("DELETE FROM confirmations WHERE id=?", (confirmation_id,))[1] != 1:   # works only once
        raise ValueError("confirmation already used")
    oid = str(uuid.uuid4())
    run("INSERT INTO orders VALUES(?,?,?,?,?,0)", (oid, user["id"], v["total"], json.dumps(v["items"]), time.time()))
    run("DELETE FROM carts WHERE user_id=?", (user["id"],))
    return track(user, oid)

def track(user, order_id):
    rows = run("SELECT * FROM orders WHERE id=? AND user_id=?", (order_id, user["id"]))[0]
    if not rows: raise ValueError("no such order")
    o = rows[0]
    step = min(4, int((time.time() - o["placed"]) / config.STAGE_SECONDS))
    return {"order_id": order_id, "status": "CANCELLED" if o["cancelled"] else STAGES[step], "total": o["total"]}

def cancel(user, order_id):
    if track(user, order_id)["status"] not in STAGES[:2]: raise ValueError("too late to cancel")
    run("UPDATE orders SET cancelled=1 WHERE id=?", (order_id,))
    return track(user, order_id)
