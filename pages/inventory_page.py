from selenium.webdriver.common.by import By
from .base_page import BasePage
from .cart_page import CartPage


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def is_loaded(self) -> bool:
        return self.find(self.TITLE).text == "Products"

    def add_item_to_cart_by_name(self, name: str) -> "InventoryPage":
        item = self.find((By.XPATH, f"//div[text()='{name}']/ancestor::div[@class='inventory_item']"))
        button = item.find_element(By.TAG_NAME, "button")
        button.click()
        return self

    def get_cart_count(self) -> int:
        try:
            return int(self.find(self.CART_BADGE).text)
        except Exception:
            return 0

    def go_to_cart(self) -> "CartPage":
        self.click(self.CART_LINK)
        return CartPage(self.driver)