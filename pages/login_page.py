from pages.base_page import BasePage
from locators.login_locators import LoginLocators
from config.config import BASE_URL


class LoginPage(BasePage):

    URL = f"{BASE_URL}/login"

    def load(self):
        self.open(self.URL)
        return self

    def login(self, username: str, password: str):
        self.log.info(f"Login attempt — user: {username}")
        self.type(LoginLocators.USERNAME, username)
        self.type(LoginLocators.PASSWORD, password)
        self.click(LoginLocators.SUBMIT_BTN)
        return self

    def logout(self):
        self.log.info("Logout")
        self.click(LoginLocators.LOGOUT_BTN)
        return self

    def get_success_message(self) -> str:
        return self.get_text(LoginLocators.SUCCESS_MSG)

    def get_error_message(self) -> str:
        return self.get_text(LoginLocators.ERROR_MSG)

    def is_login_button_displayed(self) -> bool:
        return self.is_displayed(LoginLocators.SUBMIT_BTN)
