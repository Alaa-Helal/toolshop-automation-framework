from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_INPUT = (By.CSS_SELECTOR, "[data-test='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "[data-test='password']")
    LOGIN_SUBMIT = (By.CSS_SELECTOR, "[data-test='login-submit']")
    LOGIN_ERROR = (By.CSS_SELECTOR, "[data-test='login-error']")
    EMAIL_ERROR = (By.CSS_SELECTOR, "[data-test='email-error']")
    PASSWORD_ERROR = (By.CSS_SELECTOR, "[data-test='password-error']")
    PAGE_TITLE = (By.CSS_SELECTOR, "[data-test='page-title']")
    NAV_MENU = (By.CSS_SELECTOR, "[data-test='nav-menu']")

    def load(self):
        self.open("/auth/login")
        self.find_visible(self.EMAIL_INPUT)
        return self

    def login(self, email: str, password: str):
        self.type(self.EMAIL_INPUT, email)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_SUBMIT)
        return self

    def get_error_message(self) -> str:
        for locator in (self.LOGIN_ERROR, self.EMAIL_ERROR, self.PASSWORD_ERROR):
            if self.is_visible(locator, timeout=3):
                return self.get_text(locator)
        return ""

    def is_logged_in(self) -> bool:
        return self.is_visible(self.NAV_MENU, timeout=10)
