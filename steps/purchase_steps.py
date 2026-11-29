from models.user import User
from pages.login_page import LoginPage


class PurchaseSteps:
    def __init__(self, driver):
        self.driver = driver

    def login_as(self, user: User):
        return LoginPage(self.driver).open().login(user.username, user.password)

    def buy_product(self, product_name: str) -> str:
        inventory = self.login_as(User("standard_user", "secret_sauce"))
        inventory.add_item_to_cart_by_name(product_name)
        cart = inventory.go_to_cart()
        checkout = cart.start_checkout()
        return checkout.fill_info("Ivan", "Ivanov", "123456").finish()