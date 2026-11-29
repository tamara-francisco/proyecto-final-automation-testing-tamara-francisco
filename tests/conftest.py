import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

from config import settings


@pytest.fixture

def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")
    # Evita el popup de Chrome "cambiá tu contraseña" que interrumpe el login en SauceDemo
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    if settings.HEADLESS:
        options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.fixture
def inventory_page(driver):
       """Deja al usuario logueado y devuelve la página de inventario."""
       LoginPage(driver).load().login(settings.STANDARD_USER, settings.PASSWORD)
       return InventoryPage(driver)