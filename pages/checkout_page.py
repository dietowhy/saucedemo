from selenium.webdriver.common.by import By
from .base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    ZIP = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def is_loaded(self) -> bool:
        return self.find(self.FIRST_NAME).is_displayed()

    def fill_info(self, first: str, last: str, zip_code: str) -> "CheckoutPage":
        self.type(self.FIRST_NAME, first)
        self.type(self.LAST_NAME, last)
        self.type(self.ZIP, zip_code)
        self.click(self.CONTINUE)
        return self

    def finish(self) -> str:
        self.click(self.FINISH)
        return self.find(self.COMPLETE_HEADER).text