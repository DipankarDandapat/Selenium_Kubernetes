from pages.base_page import BasePage
from locators.dashboard_locators import SauceDemoLoginLocators
from config.config import SAUCEDEMO_URL


class SauceDemoLoginPage(BasePage):

    def load(self):
        self.open(SAUCEDEMO_URL)
        return self

    def login(self, username: str, password: str):
        self.log.info(f"SauceDemo login — user: {username}")
        self.type(SauceDemoLoginLocators.USERNAME, username)
        self.type(SauceDemoLoginLocators.PASSWORD, password)
        self.click(SauceDemoLoginLocators.LOGIN_BTN)
        from pages.inventory_page import InventoryPage
        from locators.dashboard_locators import InventoryLocators
        self.wait.until_present(InventoryLocators.ADD_BACKPACK)
        return InventoryPage(self.driver)

    def attempt_login(self, username: str, password: str):
        """Submit credentials without expecting a page transition (e.g. negative tests)."""
        self.log.info(f"Attempting login — user: {username}")
        self.type(SauceDemoLoginLocators.USERNAME, username)
        self.type(SauceDemoLoginLocators.PASSWORD, password)
        self.click(SauceDemoLoginLocators.LOGIN_BTN)
        return self

    def get_error_message(self) -> str:
        return self.get_text(SauceDemoLoginLocators.ERROR_MSG)
