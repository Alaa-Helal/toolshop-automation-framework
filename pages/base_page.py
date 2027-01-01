from selenium.common.exceptions import (
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from config.config import Config
from core.logger import get_logger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)
        self.logger = get_logger(self.__class__.__name__)

    def open(self, path: str = ""):
        url = f"{Config.BASE_URL.rstrip('/')}/{path.lstrip('/')}"
        self.logger.info(f"Opening URL: {url}")
        self.driver.get(url)

    def _retry_on_stale(self, action, retries: int = Config.RETRY_COUNT):
        last_error = None
        for attempt in range(1, retries + 1):
            try:
                return action()
            except StaleElementReferenceException as err:
                last_error = err
                self.logger.warning(
                    f"StaleElementReferenceException caught (attempt {attempt}/{retries}). Retrying..."
                )
        raise last_error

    def find_visible(self, locator):
        return self._retry_on_stale(
            lambda: self.wait.until(EC.visibility_of_element_located(locator))
        )

    def find_clickable(self, locator):
        return self._retry_on_stale(
            lambda: self.wait.until(EC.element_to_be_clickable(locator))
        )

    def find_all_visible(self, locator):
        return self._retry_on_stale(
            lambda: self.wait.until(EC.visibility_of_all_elements_located(locator))
        )

    def click(self, locator):
        self.logger.info(f"CLICK: {locator}")
        def _do_click():
            el = self.wait.until(EC.element_to_be_clickable(locator))
            el.click()
        self._retry_on_stale(_do_click)

    def type(self, locator, text: str, clear_first: bool = True):
        display_text = "***" if "password" in str(locator).lower() else text
        self.logger.info(f"TYPE: '{display_text}' into {locator}")
        def _do_type():
            el = self.wait.until(EC.visibility_of_element_located(locator))
            if clear_first:
                el.clear()
            el.send_keys(text)
        self._retry_on_stale(_do_type)

    def get_text(self, locator) -> str:
        return self._retry_on_stale(
            lambda: self.wait.until(EC.visibility_of_element_located(locator)).text.strip()
        )

    def select_by_value(self, locator, value: str):
        self.logger.info(f"SELECT value='{value}' in {locator}")
        def _do_select():
            el = self.wait.until(EC.visibility_of_element_located(locator))
            Select(el).select_by_value(value)
        self._retry_on_stale(_do_select)

    def is_visible(self, locator, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_for_url_contains(self, fragment: str):
        self.wait.until(EC.url_contains(fragment))
