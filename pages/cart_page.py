from selenium.webdriver.common.by import By
from .base_page import BasePage
from .checkout_page import CheckoutPage


class CartPage(BasePage):
    CHECKOUT_BTN = (By.ID, "checkout")
    CART_ITEM = (By.CLASS_NAME, "cart_item")

    def is_loaded(self) -> bool:
        return self.find(self.CHECKOUT_BTN).is_displayed()

    def get_item_names(self) -> list[str]:
        items = self.find_all(self.CART_ITEM)
        return [item.find_element(By.CLASS_NAME, "inventory_item_name").text for item in items]

    def start_checkout(self) -> "CheckoutPage":
        self.click(self.CHECKOUT_BTN)
        return CheckoutPage(self.driver)