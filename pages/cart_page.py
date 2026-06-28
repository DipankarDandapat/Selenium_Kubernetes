from pages.base_page import BasePage
from locators.dashboard_locators import CartLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage(BasePage):

    def get_item_count(self) -> int:
        items = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(CartLocators.CART_ITEMS)
        )
        return len(items)

    def proceed_to_checkout(self):
        self.log.info("Proceed to checkout")
        self.click(CartLocators.CHECKOUT_BTN)
        from pages.checkout_page import CheckoutPage
        return CheckoutPage(self.driver)

    def continue_shopping(self):
        self.click(CartLocators.CONTINUE_BTN)
        from pages.inventory_page import InventoryPage
        return InventoryPage(self.driver)
