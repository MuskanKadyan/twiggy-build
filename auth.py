# Sign up, log in, tokens. Passwords and tokens are never stored as plain text.
import hashlib, json, secrets, uuid
from db import run
from data import RESTAURANTS, ALLERGENS
from guardrails import clean_allergen

def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()

def hash_password(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt.encode(), n=2**14, r=8, p=1).hex()

def make_profile(p):
    if p.get("diet") not in ("veg", "jain", "eggetarian", "nonveg"):
        raise ValueError("diet must be veg, jain, eggetarian or nonveg")
    spots = [r for r in RESTAURANTS.values() if r["city"] == p.get("city")]
    if not spots:
        raise ValueError("unknown city")
    lat, lng = p.get("lat"), p.get("lng")
    if lat is None or lng is None:   # no address given: use the middle of the city
        lat = sum(r["lat"] for r in spots) / len(spots)
        lng = sum(r["lng"] for r in spots) / len(spots)
    return {"diet": p["diet"], "city": p["city"], "lat": lat, "lng": lng,
            "address": p.get("address", ""), "budget": p.get("budget", 500),
            "allergens": [clean_allergen(a) for a in p.get("allergens", [])]}

def new_token(user_id):
    token = secrets.token_urlsafe(32)
    run("UPDATE users SET token=? WHERE id=?", (digest(token), user_id))
    return token

def sign_up(email, password, profile):
    if len(password) < 8:
        raise ValueError("password needs 8 characters")
    if run("SELECT 1 FROM users WHERE email=?", (email,))[0]:
        raise ValueError("email already registered")
    uid, salt = str(uuid.uuid4()), secrets.token_hex(16)
    run("INSERT INTO users VALUES(?,?,?,?,?,?)",
        (uid, email, hash_password(password, salt), salt, "", json.dumps(make_profile(profile))))
    return new_token(uid)

def log_in(email, password):
    rows = run("SELECT * FROM users WHERE email=?", (email,))[0]
    if not rows or not secrets.compare_digest(rows[0]["password"], hash_password(password, rows[0]["salt"])):
        raise ValueError("wrong email or password")
    return new_token(rows[0]["id"])

def user_from_token(token):
    rows = run("SELECT id, profile FROM users WHERE token=?", (digest(token),))[0]
    return {"id": rows[0]["id"], **json.loads(rows[0]["profile"])} if rows else None
