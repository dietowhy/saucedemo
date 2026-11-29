from selenium.webdriver.common.by import By
from .base_page import BasePage
from .inventory_page import InventoryPage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR_MSG = (By.CSS_SELECTOR, "[data-test='error']")

    def is_loaded(self) -> bool:
        return self.find(self.LOGIN_BTN).is_displayed()

    def login(self, username: str, password: str) -> "InventoryPage":
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)
        return InventoryPage(self.driver)

    def get_error_message(self) -> str:
        return self.find(self.ERROR_MSG).text