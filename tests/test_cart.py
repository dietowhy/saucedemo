import allure
from pages.login_page import LoginPage
from models.user import STANDARD_USER


@allure.feature("Cart")
class TestCart:

    @allure.story("Товар отображается в корзине")
    def test_item_in_cart(self, browser):
        inventory = LoginPage(browser).open().login(STANDARD_USER.username, STANDARD_USER.password)
        inventory.add_item_to_cart_by_name("Sauce Labs Backpack")
        cart = inventory.go_to_cart()
        assert "Sauce Labs Backpack" in cart.get_item_names()