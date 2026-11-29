import pytest

from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


def test_ordenar_productos_por_precio_ascendente(inventory_page):
    inventory_page.sort_by("Price (low to high)")

    precios = inventory_page.get_product_prices()
    assert precios == sorted(precios)


def test_logout(driver, inventory_page):
    inventory_page.logout()

    assert LoginPage(driver).is_login_button_visible()