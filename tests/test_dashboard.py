import logging
import pytest
from pages.saucedemo_login_page import SauceDemoLoginPage
from pages.dashboard_page import DashboardPage

log = logging.getLogger(__name__)

_USER = "standard_user"
_PASS = "secret_sauce"


def _logged_in_dashboard(driver) -> DashboardPage:
    """Helper: login and cast inventory page as dashboard."""
    inventory = SauceDemoLoginPage(driver).load().login(_USER, _PASS)
    return DashboardPage(inventory.driver)


@pytest.mark.smoke
class TestDashboard:

    def test_dashboard_title(self, driver):
        """Dashboard page title is 'Products'."""
        log.info("TC-D01: Verify dashboard page title")
        dashboard = _logged_in_dashboard(driver)
        assert dashboard.get_page_title() == "Products"

    def test_products_are_listed(self, driver):
        """At least one product is visible on the dashboard."""
        log.info("TC-D02: Verify products are listed")
        dashboard = _logged_in_dashboard(driver)
        names = dashboard.get_all_product_names()
        assert len(names) > 0

    @pytest.mark.regression
    def test_sort_products_by_price_low_to_high(self, driver):
        """Products sorted low→high are in ascending price order."""
        log.info("TC-D03: Sort products low to high")
        dashboard = _logged_in_dashboard(driver)
        dashboard.sort_products("lohi")
        prices = dashboard.get_all_product_prices()
        assert prices == sorted(prices)

    @pytest.mark.regression
    def test_sort_products_by_price_high_to_low(self, driver):
        """Products sorted high→low are in descending price order."""
        log.info("TC-D04: Sort products high to low")
        dashboard = _logged_in_dashboard(driver)
        dashboard.sort_products("hilo")
        prices = dashboard.get_all_product_prices()
        assert prices == sorted(prices, reverse=True)

    @pytest.mark.regression
    def test_sort_products_by_name_a_to_z(self, driver):
        """Products sorted A→Z are in alphabetical order."""
        log.info("TC-D05: Sort products A to Z")
        dashboard = _logged_in_dashboard(driver)
        dashboard.sort_products("az")
        names = dashboard.get_all_product_names()
        assert names == sorted(names)

    @pytest.mark.sanity
    def test_dashboard_logout(self, driver):
        """User can logout from dashboard via burger menu."""
        log.info("TC-D06: Logout from dashboard")
        dashboard = _logged_in_dashboard(driver)
        dashboard.logout()
        assert "saucedemo.com" in dashboard.get_current_url()
