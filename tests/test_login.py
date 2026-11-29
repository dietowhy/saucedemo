import pytest
import allure
from models.user import STANDARD_USER, LOCKED_USER
from pages.login_page import LoginPage


@allure.feature("Login")
class TestLogin:

    @allure.story("Успешный вход")
    def test_valid_login(self, browser):
        with allure.step("Открыть страницу логина и войти"):
            inventory = LoginPage(browser).open().login(STANDARD_USER.username, STANDARD_USER.password)
        assert inventory.is_loaded()

    @allure.story("Неверный пароль")
    def test_invalid_password(self, browser):
        page = LoginPage(browser).open()
        page.login(STANDARD_USER.username, "wrong_password")
        assert "Username and password do not match" in page.get_error_message()

    @allure.story("Заблокированный пользователь")
    def test_locked_user(self, browser):
        page = LoginPage(browser).open()
        page.login(LOCKED_USER.username, LOCKED_USER.password)
        assert "locked out" in page.get_error_message()