import logging
import pytest
from pages.saucedemo_login_page import SauceDemoLoginPage

log = logging.getLogger(__name__)


@pytest.mark.smoke
class TestCheckout:

    def test_add_single_item_to_cart(self, driver, checkout_data):
        """Add one item → cart badge shows 1."""
        log.info("TC-C01: Add single item to cart")
        user = checkout_data["valid_user"]
        inventory = SauceDemoLoginPage(driver).load().login(user["username"], user["password"])
        inventory.add_backpack()
        assert inventory.get_cart_count() == "1"

    def test_add_multiple_items_to_cart(self, driver, checkout_data):
        """Add two items → cart badge shows 2."""
        log.info("TC-C02: Add multiple items to cart")
        user = checkout_data["valid_user"]
        inventory = SauceDemoLoginPage(driver).load().login(user["username"], user["password"])
        inventory.add_backpack().add_bike_light()
        assert inventory.get_cart_count() == "2"

    @pytest.mark.regression
    def test_full_checkout_flow(self, driver, checkout_data):
        """End-to-end: add item → checkout → order confirmation."""
        log.info("TC-C03: Full checkout flow")
        user = checkout_data["valid_user"]
        ship = checkout_data["shipping_info"]
        inventory = SauceDemoLoginPage(driver).load().login(user["username"], user["password"])
        confirmation = (
            inventory.add_backpack()
            .go_to_cart()
            .proceed_to_checkout()
            .fill_info(ship["first_name"], ship["last_name"], ship["postal_code"])
            .finish()
        )
        assert "Thank you for your order!" in confirmation.get_confirmation_text()

    @pytest.mark.regression
    def test_cart_item_count_in_cart_page(self, driver, checkout_data):
        """Cart page shows correct number of items."""
        log.info("TC-C04: Verify cart item count on cart page")
        user = checkout_data["valid_user"]
        inventory = SauceDemoLoginPage(driver).load().login(user["username"], user["password"])
        cart = inventory.add_backpack().add_bike_light().go_to_cart()
        assert cart.get_item_count() == 2

    @pytest.mark.negative
    def test_locked_out_user_login(self, driver, checkout_data):
        """Locked-out user sees error message and cannot proceed."""
        log.info("TC-C05: Locked-out user login blocked")
        user = checkout_data["locked_user"]
        login_page = SauceDemoLoginPage(driver).load()
        login_page.attempt_login(user["username"], user["password"])
        assert "locked out" in login_page.get_error_message().lower()

    @pytest.mark.sanity
    def test_checkout_page_url_after_login(self, driver, checkout_data):
        """After login, URL contains /inventory."""
        log.info("TC-C06: Verify URL after successful login")
        user = checkout_data["valid_user"]
        inventory = SauceDemoLoginPage(driver).load().login(user["username"], user["password"])
        assert "inventory" in inventory.get_current_url()
