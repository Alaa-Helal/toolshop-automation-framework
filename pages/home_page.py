from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    PRODUCT_CARDS = (By.CSS_SELECTOR, "a.card")
    PRODUCT_NAME = (By.CSS_SELECTOR, "[data-test='product-name']")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "[data-test='product-price']")
    SORT_SELECT = (By.CSS_SELECTOR, "[data-test='sort']")
    SEARCH_INPUT = (By.CSS_SELECTOR, "[data-test='search-query']")
    SEARCH_SUBMIT = (By.CSS_SELECTOR, "[data-test='search-submit']")
    SEARCH_RESET = (By.CSS_SELECTOR, "[data-test='search-reset']")
    NAV_SIGN_IN = (By.CSS_SELECTOR, "[data-test='nav-sign-in']")
    NAV_CART = (By.CSS_SELECTOR, "[data-test='nav-cart']")
    CART_QUANTITY = (By.CSS_SELECTOR, "[data-test='cart-quantity']")
    SEARCH_COMPLETED = (By.CSS_SELECTOR, "[data-test='search_completed']")
    SORTING_COMPLETED = (By.CSS_SELECTOR, "[data-test='sorting_completed']")

    def load(self):
        self.open("/")
        self.find_all_visible(self.PRODUCT_CARDS)
        return self

    def get_product_names(self) -> list[str]:
        elements = self.find_all_visible(self.PRODUCT_NAME)
        return [el.text.strip() for el in elements]

    def get_product_prices(self) -> list[float]:
        elements = self.find_all_visible(self.PRODUCT_PRICE)
        return [float(el.text.replace("$", "").strip()) for el in elements]

    def get_product_count(self) -> int:
        return len(self.find_all_visible(self.PRODUCT_CARDS))

    def sort_by(self, value: str):
        self.select_by_value(self.SORT_SELECT, value)
        self.wait.until(lambda d: len(d.find_elements(*self.PRODUCT_CARDS)) > 0)
        return self

    def search_product(self, term: str):
        self.type(self.SEARCH_INPUT, term)
        self.click(self.SEARCH_SUBMIT)
        self.is_visible(self.SEARCH_COMPLETED, timeout=10)
        return self

    def open_first_product(self):
        cards = self.find_all_visible(self.PRODUCT_CARDS)
        self.logger.info("CLICK: first product card")
        cards[0].click()

    def open_product_by_index(self, index: int = 0):
        cards = self.find_all_visible(self.PRODUCT_CARDS)
        self.logger.info(f"CLICK: product card index={index}")
        cards[index].click()

    def go_to_login(self):
        self.click(self.NAV_SIGN_IN)

    def go_to_cart(self):
        self.click(self.NAV_CART)

    def get_cart_badge_count(self) -> int:
        if self.is_visible(self.CART_QUANTITY, timeout=3):
            text = self.get_text(self.CART_QUANTITY)
            return int(text) if text.isdigit() else 0
        return 0
