# ETA = cooking time + travel time
from math import radians, sin, cos, asin, sqrt
import config

def km(lat1, lng1, lat2, lng2):   # haversine formula: distance on a round earth
    a = sin(radians(lat2 - lat1) / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(radians(lng2 - lng1) / 2) ** 2
    return 12742 * asin(sqrt(a))

def eta(user, restaurant, prep_minutes):
    travel = km(user["lat"], user["lng"], restaurant["lat"], restaurant["lng"]) / config.SPEED_KMPH * 60
    return round(prep_minutes + travel)