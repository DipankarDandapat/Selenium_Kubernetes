from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.config import EXPLICIT_WAIT


class WaitUtils:
    def __init__(self, driver, timeout: int = EXPLICIT_WAIT):
        self._wait = WebDriverWait(driver, timeout)

    def until_visible(self, locator):
        return self._wait.until(EC.visibility_of_element_located(locator))

    def until_clickable(self, locator):
        return self._wait.until(EC.element_to_be_clickable(locator))

    def until_present(self, locator):
        return self._wait.until(EC.presence_of_element_located(locator))

    def until_text_present(self, locator, text: str) -> bool:
        return self._wait.until(EC.text_to_be_present_in_element(locator, text))

    def until_invisible(self, locator) -> bool:
        return self._wait.until(EC.invisibility_of_element_located(locator))

    def until_url_contains(self, partial_url: str) -> bool:
        return self._wait.until(EC.url_contains(partial_url))
