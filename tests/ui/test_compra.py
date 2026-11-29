import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_reader import read_csv

pytestmark = pytest.mark.ui

PRODUCTO = "Sauce Labs Backpack"
CHECKOUT_DATA = read_csv("checkout_data.csv")


def test_agregar_producto_al_carrito(driver, inventory_page):
    inventory_page.add_product_to_cart(PRODUCTO)
    assert inventory_page.get_cart_count() == 1

    inventory_page.go_to_cart()
    assert PRODUCTO in CartPage(driver).get_item_names()


@pytest.mark.parametrize(
    "datos",
    CHECKOUT_DATA,
    ids=[d["first_name"] for d in CHECKOUT_DATA],
)
def test_checkout_completo(driver, inventory_page, datos):
    inventory_page.add_product_to_cart(PRODUCTO)
    inventory_page.go_to_cart()
    CartPage(driver).go_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_information(
        datos["first_name"], datos["last_name"], datos["postal_code"]
    )
    checkout_page.finish()

    assert checkout_page.get_confirmation_message() == "Thank you for your order!"