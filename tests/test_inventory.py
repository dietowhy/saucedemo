import pytest
import allure
from pages.login_page import LoginPage
from models.user import STANDARD_USER


@allure.feature("Inventory")
class TestInventory:

    @pytest.fixture(autouse=True)
    def login(self, browser):
        self.inventory = LoginPage(browser).open().login(STANDARD_USER.username, STANDARD_USER.password)

    @pytest.mark.parametrize("product", ["Sauce Labs Backpack", "Sauce Labs Bike Light"])
    @allure.story("Добавление товара в корзину")
    def test_add_to_cart(self, product):
        with allure.step(f"Добавить '{product}'"):
            self.inventory.add_item_to_cart_by_name(product)
        assert self.inventory.get_cart_count() == 1

    @allure.story("Счетчик корзины")
    def test_cart_counter_increases(self):
        self.inventory.add_item_to_cart_by_name("Sauce Labs Backpack")
        self.inventory.add_item_to_cart_by_name("Sauce Labs Bike Light")
        assert self.inventory.get_cart_count() == 2