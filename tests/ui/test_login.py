import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_reader import read_json

pytestmark = pytest.mark.ui

LOGIN_DATA = read_json("login_data.json")


@pytest.mark.parametrize(
    "caso",
    LOGIN_DATA["validos"],
    ids=[c["id"] for c in LOGIN_DATA["validos"]],
)
def test_login_exitoso(driver, caso):
    LoginPage(driver).load().login(caso["username"], caso["password"])

    assert InventoryPage(driver).get_title() == "Products"


@pytest.mark.parametrize(
    "caso",
    LOGIN_DATA["invalidos"],
    ids=[c["id"] for c in LOGIN_DATA["invalidos"]],
)
def test_login_invalido(driver, caso):
    login_page = LoginPage(driver).load()
    login_page.login(caso["username"], caso["password"])

    assert caso["error_esperado"] in login_page.get_error_message()