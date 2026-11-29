import os

BASE_URL = "https://www.saucedemo.com"
TIMEOUT = 10
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"