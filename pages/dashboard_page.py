from pages.base_page import BasePage
from locators.dashboard_locators import DashboardLocators


class DashboardPage(BasePage):

    def get_page_title(self) -> str:
        return self.get_text(DashboardLocators.PAGE_TITLE)

    def get_cart_count(self) -> str:
        return self.get_text(DashboardLocators.CART_BADGE)

    def go_to_cart(self):
        self.log.info("Navigating to cart")
        self.click(DashboardLocators.CART_LINK)
        from pages.cart_page import CartPage
        return CartPage(self.driver)

    def sort_products(self, option_value: str):
        from selenium.webdriver.support.ui import Select
        self.log.info(f"Sorting products by: {option_value}")
        select = Select(self.wait.until_visible(DashboardLocators.SORT_DROPDOWN))
        select.select_by_value(option_value)
        return self

    def get_all_product_names(self) -> list[str]:
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.support.ui import WebDriverWait
        elements = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(DashboardLocators.PRODUCT_NAMES)
        )
        return [e.text for e in elements]

    def get_all_product_prices(self) -> list[float]:
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.support.ui import WebDriverWait
        elements = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located(DashboardLocators.PRODUCT_PRICES)
        )
        return [float(e.text.replace("$", "")) for e in elements]

    def logout(self):
        self.log.info("Logout from dashboard")
        self.click(DashboardLocators.BURGER_MENU)
        self.click(DashboardLocators.LOGOUT_LINK)
