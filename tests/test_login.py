import logging
import pytest
from pages.login_page import LoginPage

log = logging.getLogger(__name__)


@pytest.mark.smoke
class TestLogin:

    def test_successful_login(self, driver, login_data):
        """Valid credentials → secure area flash message."""
        log.info("TC-L01: Successful login with valid credentials")
        creds = login_data["valid_credentials"]
        page = LoginPage(driver).load().login(creds["username"], creds["password"])
        assert "You logged into a secure area!" in page.get_success_message()

    @pytest.mark.negative
    def test_invalid_username(self, driver, login_data):
        """Invalid username → error flash message."""
        log.info("TC-L02: Login with invalid username")
        bad = login_data["invalid_credentials"][0]
        page = LoginPage(driver).load().login(bad["username"], bad["password"])
        assert bad["expected_error"] in page.get_error_message()

    @pytest.mark.negative
    def test_invalid_password(self, driver, login_data):
        """Valid username but wrong password → error flash message."""
        log.info("TC-L03: Login with invalid password")
        bad = login_data["invalid_credentials"][1]
        page = LoginPage(driver).load().login(bad["username"], bad["password"])
        assert bad["expected_error"] in page.get_error_message()

    @pytest.mark.regression
    def test_logout(self, driver, login_data):
        """Successful login followed by logout returns to login page."""
        log.info("TC-L04: Logout after successful login")
        creds = login_data["valid_credentials"]
        page = LoginPage(driver).load().login(creds["username"], creds["password"])
        page.logout()
        assert page.is_login_button_displayed()

    @pytest.mark.sanity
    def test_login_page_title(self, driver):
        """Login page has correct browser title."""
        log.info("TC-L05: Verify login page title")
        page = LoginPage(driver).load()
        assert "The Internet" in page.get_title()

    @pytest.mark.regression
    def test_empty_credentials(self, driver):
        """Submitting empty form → validation error."""
        log.info("TC-L06: Login with empty credentials")
        page = LoginPage(driver).load().login("", "")
        error = page.get_error_message()
        assert "username" in error.lower() or "password" in error.lower()
