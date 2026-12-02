import os
from pathlib import Path

BASE_URL = "https://www.saucedemo.com"
TIMEOUT = 10
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"

# Credenciales públicas de SauceDemo
STANDARD_USER = "standard_user"
PASSWORD = "secret_sauce"

# Rutas del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"

# API pública para las pruebas de API
API_BASE_URL = "https://jsonplaceholder.typicode.com"
API_TIMEOUT = 10