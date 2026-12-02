from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    PAGE_TITLE = (By.CLASS_NAME, "title")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def get_title(self):
        return self.get_text(self.PAGE_TITLE)

    def add_product_to_cart(self, product_name):
        # El id del botón sigue este patrón: add-to-cart-sauce-labs-backpack
        slug = product_name.lower().replace(" ", "-")
        self.click((By.ID, f"add-to-cart-{slug}"))

    def get_cart_count(self):
        # El badge solo existe cuando hay productos: espera a que aparezca y lo lee
        return int(self.get_text(self.CART_BADGE))

    def go_to_cart(self):
        self.click(self.CART_LINK)

    def sort_by(self, option_text):
        Select(self.find(self.SORT_DROPDOWN)).select_by_visible_text(option_text)

    def get_product_prices(self):
        return [float(price.replace("$", "")) for price in self.get_texts(self.PRODUCT_PRICES)]

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)