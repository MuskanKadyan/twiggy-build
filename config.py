import os
DB_FILE = os.getenv("DB_FILE", "twiggy.db")
SPEED_KMPH = 20             # assumed delivery bike speed
CONFIRM_SECONDS = 300       # confirmation id lives 5 minutes
LARGE_ORDER = 2000          # above this we ask the user again
STAGE_SECONDS = 60          # order moves one stage every minute
