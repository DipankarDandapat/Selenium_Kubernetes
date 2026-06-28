import logging
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from config.config import SELENIUM_HUB, IMPLICIT_WAIT

log = logging.getLogger(__name__)


class DriverManager:
    """Factory for creating local or remote WebDriver instances."""

    @staticmethod
    def get_driver(browser: str = "chrome") -> webdriver.Remote:
        browser = browser.lower()
        log.info(f"Creating '{browser}' driver → hub: {SELENIUM_HUB}")

        if browser == "chrome":
            options = ChromeOptions()
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-extensions")
            driver = webdriver.Remote(command_executor=SELENIUM_HUB, options=options)

        elif browser == "firefox":
            options = FirefoxOptions()
            options.add_argument("--headless")
            driver = webdriver.Remote(command_executor=SELENIUM_HUB, options=options)

        else:
            raise ValueError(f"Unsupported browser: '{browser}'")

        driver.implicitly_wait(IMPLICIT_WAIT)
        driver.maximize_window()
        log.info(f"Driver ready — session: {driver.session_id}")
        return driver

    @staticmethod
    def quit_driver(driver) -> None:
        if driver:
            log.info(f"Quitting driver — session: {driver.session_id}")
            driver.quit()
