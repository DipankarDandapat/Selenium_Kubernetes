from pages.base_page import BasePage
from locators.dashboard_locators import InventoryLocators


class InventoryPage(BasePage):

    def add_backpack(self):
        self.log.info("Add Backpack to cart")
        self.click(InventoryLocators.ADD_BACKPACK)
        return self

    def add_bike_light(self):
        self.log.info("Add Bike Light to cart")
        self.click(InventoryLocators.ADD_BIKE_LIGHT)
        return self

    def get_cart_count(self) -> str:
        return self.get_text(InventoryLocators.CART_BADGE)

    def go_to_cart(self):
        self.log.info("Go to cart")
        self.click(InventoryLocators.CART_LINK)
        from pages.cart_page import CartPage
        return CartPage(self.driver)
