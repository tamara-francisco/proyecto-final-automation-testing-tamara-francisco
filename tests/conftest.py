import base64

import pytest
import pytest_html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config import settings
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.screenshot import save_screenshot


def pytest_html_report_title(report):
    report.title = "Reporte de pruebas automatizadas - SauceDemo"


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


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Se ejecuta tras cada fase de cada test. Si falló, saca un screenshot y lo suma al reporte."""
    outcome = yield
    report = outcome.get_result()

    if report.when in ("setup", "call") and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            path = save_screenshot(driver, item.name)
            encoded = base64.b64encode(path.read_bytes()).decode()

            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.png(encoded))
            report.extras = extras