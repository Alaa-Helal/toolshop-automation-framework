from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC


class ProductPage(BasePage):
    PRODUCT_NAME = (By.CSS_SELECTOR, "[data-test='product-name']")
    UNIT_PRICE = (By.CSS_SELECTOR, "[data-test='unit-price']")
    DESCRIPTION = (By.CSS_SELECTOR, "[data-test='product-description']")
    QUANTITY_INPUT = (By.CSS_SELECTOR, "[data-test='quantity']")
    INCREASE_QTY = (By.CSS_SELECTOR, "[data-test='increase-quantity']")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "[data-test='add-to-cart']")
    TOAST_MESSAGE = (By.CSS_SELECTOR, ".toast-message, [role='alert']")
    NAV_CART = (By.CSS_SELECTOR, "[data-test='nav-cart']")

    def get_name(self) -> str:
        return self.get_text(self.PRODUCT_NAME)

    def get_price(self) -> float:
        text = self.get_text(self.UNIT_PRICE).replace("$", "").strip()
        return float(text)

    def get_description(self) -> str:
        return self.get_text(self.DESCRIPTION)

    def set_quantity(self, qty: int):
        self.type(self.QUANTITY_INPUT, str(qty))
        return self

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BTN)
        self.is_visible(self.TOAST_MESSAGE, timeout=8)
        return self

    def go_to_cart(self):
        try:
            self.wait.until(EC.invisibility_of_element_located(self.TOAST_MESSAGE))
        except TimeoutException:
            pass

        try:
            self.click(self.NAV_CART)
        except TimeoutException:
            self.logger.warning("NAV_CART not clickable in time; falling back to JS click / checkout.")
            elements = self.driver.find_elements(*self.NAV_CART)
            if elements:
                self.driver.execute_script("arguments[0].click();", elements[0])
            else:
                self.open("/checkout")
