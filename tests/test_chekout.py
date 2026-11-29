import pytest
import allure
from steps.purchase_steps import PurchaseSteps


@allure.feature("Checkout")
class TestCheckout:

    @allure.story("Полный цикл покупки")
    def test_full_purchase(self, browser):
        steps = PurchaseSteps(browser)
        result = steps.buy_product("Sauce Labs Backpack")
        assert result == "Thank you for your order!"