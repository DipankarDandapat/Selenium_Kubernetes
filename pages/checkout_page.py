from pages.base_page import BasePage
from locators.dashboard_locators import CheckoutLocators


class CheckoutPage(BasePage):

    def fill_info(self, first: str, last: str, postal: str):
        self.log.info(f"Fill checkout info: {first} {last} {postal}")
        self.type(CheckoutLocators.FIRST_NAME, first)
        self.type(CheckoutLocators.LAST_NAME, last)
        self.type(CheckoutLocators.POSTAL_CODE, postal)
        self.click(CheckoutLocators.CONTINUE_BTN)
        return self

    def finish(self):
        self.log.info("Finish order")
        self.click(CheckoutLocators.FINISH_BTN)
        return self

    def get_confirmation_text(self) -> str:
        return self.get_text(CheckoutLocators.CONFIRMATION_HEADER)

    def get_item_total(self) -> str:
        return self.get_text(CheckoutLocators.ITEM_TOTAL)
