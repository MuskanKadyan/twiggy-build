# Loads the given dataset once, when the app starts
import json
from pathlib import Path

def load(name):
    return json.loads((Path(__file__).parent / "data" / f"{name}.json").read_text())

RESTAURANTS = {r["id"]: r for r in load("restaurants")}
DISHES = {d["id"]: d for d in load("dishes")}
ALLERGENS = {a for d in DISHES.values() for a in d["allergens"]}