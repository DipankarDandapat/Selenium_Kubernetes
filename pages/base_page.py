import logging
from utilities.wait_utils import WaitUtils


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)
        self.log = logging.getLogger(self.__class__.__name__)

    def open(self, url: str):
        self.log.info(f"Navigating to: {url}")
        self.driver.get(url)

    def click(self, locator):
        self.log.debug(f"Click → {locator}")
        self.wait.until_clickable(locator).click()

    def type(self, locator, text: str):
        self.log.debug(f"Type '{text}' → {locator}")
        element = self.wait.until_visible(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator) -> str:
        return self.wait.until_present(locator).text

    def is_displayed(self, locator) -> bool:
        return self.wait.until_visible(locator).is_displayed()

    def get_title(self) -> str:
        return self.driver.title

    def get_current_url(self) -> str:
        return self.driver.current_url

    def take_screenshot(self, path: str) -> None:
        self.driver.save_screenshot(path)
        self.log.info(f"Screenshot saved: {path}")
