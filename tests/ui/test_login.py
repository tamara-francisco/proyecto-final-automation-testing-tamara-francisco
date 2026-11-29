import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


def test_login_exitoso(driver):
    login_page = LoginPage(driver).load()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert inventory_page.get_title() == "Products"


def test_login_credenciales_invalidas(driver):
    login_page = LoginPage(driver).load()
    login_page.login("usuario_falso", "clave_incorrecta")

    assert "Username and password do not match" in login_page.get_error_message()