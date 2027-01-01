from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from selenium.webdriver.support.ui import Select


class CartPage(BasePage):
    PRODUCT_TITLES = (By.CSS_SELECTOR, "[data-test='product-title']")
    PRODUCT_QUANTITIES = (By.CSS_SELECTOR, "[data-test='product-quantity']")
    PRODUCT_PRICES = (By.CSS_SELECTOR, "[data-test='product-price']")
    LINE_PRICES = (By.CSS_SELECTOR, "[data-test='line-price']")
    CART_TOTAL = (By.CSS_SELECTOR, "[data-test='cart-total']")
    REMOVE_BTN = (By.CSS_SELECTOR, "a.btn.btn-danger")
    PROCEED_1 = (By.CSS_SELECTOR, "[data-test='proceed-1']")
    PROCEED_2 = (By.CSS_SELECTOR, "[data-test='proceed-2']")
    PROCEED_3 = (By.CSS_SELECTOR, "[data-test='proceed-3']")

    # Billing address fields
    STREET = (By.CSS_SELECTOR, "[data-test='street']")
    CITY = (By.CSS_SELECTOR, "[data-test='city']")
    STATE = (By.CSS_SELECTOR, "[data-test='state']")
    COUNTRY = (By.CSS_SELECTOR, "[data-test='country']")
    POSTAL_CODE = (By.CSS_SELECTOR, "[data-test='postal_code']")

    # Payment
    PAYMENT_METHOD = (By.CSS_SELECTOR, "[data-test='payment-method']")
    FINISH_BTN = (By.CSS_SELECTOR, "[data-test='finish']")
    PAYMENT_SUCCESS = (By.CSS_SELECTOR, "[data-test='payment-success-message']")

    def load(self):
        self.open("/checkout")
        return self

    def get_item_titles(self) -> list[str]:
        return [el.text.strip() for el in self.find_all_visible(self.PRODUCT_TITLES)]

    def get_cart_total(self) -> float:
        text = self.get_text(self.CART_TOTAL).replace("$", "").strip()
        return float(text)

    def change_first_item_quantity(self, qty: int):
        self.type(self.PRODUCT_QUANTITIES, str(qty))
        # Blur input to trigger total recalculation
        self.click(self.CART_TOTAL)
        return self

    def get_first_item_quantity(self) -> int:
        el = self.find_visible(self.PRODUCT_QUANTITIES)
        return int(el.get_attribute("value"))

    def remove_first_item(self):
        self.click(self.REMOVE_BTN)
        return self

    def proceed_step_1(self):
        self.click(self.PROCEED_1)
        return self

    def proceed_step_2(self):
        self.click(self.PROCEED_2)
        return self

    def fill_billing_address(self, address: dict):
        self.type(self.STREET, address["street"])
        self.type(self.CITY, address["city"])
        self.type(self.STATE, address["state"])

        country_el = self.find_visible(self.COUNTRY)
        if country_el.tag_name.lower() == "select":
            select = Select(country_el)
            target = address["country"].strip().lower()
            matched = False
            for opt in select.options:
                val = (opt.get_attribute("value") or "").strip()
                txt = opt.text.strip()
                if target in txt.lower() or target == val.lower():
                    select.select_by_visible_text(txt)
                    matched = True
                    break
            if not matched:
                for opt in select.options:
                    val = (opt.get_attribute("value") or "").strip()
                    if val:
                        select.select_by_value(val)
                        break
        else:
            self.type(self.COUNTRY, address["country"])

        self.type(self.POSTAL_CODE, address["postal_code"])
        return self

    def proceed_step_3(self):
        if self.is_visible(self.PAYMENT_METHOD, timeout=3):
            self.logger.info("Already on payment step; skipping PROCEED_3.")
            return self

        try:
            self.click(self.PROCEED_3)
        except TimeoutException:
            if self.is_visible(self.PAYMENT_METHOD, timeout=5):
                return self
            self.logger.warning("PROCEED_3 not clickable in time; retrying via JS click.")
            els = self.driver.find_elements(*self.PROCEED_3)
            if els:
                self.driver.execute_script("arguments[0].click();", els[0])
            else:
                raise
        return self

    def select_payment_method(self, value: str = "cash-on-delivery"):
        select_el = self.wait.until(EC.presence_of_element_located(self.PAYMENT_METHOD))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_el)

        select = Select(select_el)
        available_values = [
            (opt.get_attribute("value") or "").strip()
            for opt in select.options
            if (opt.get_attribute("value") or "").strip()
        ]

        if value in available_values:
            self.select_by_value(self.PAYMENT_METHOD, value)
        else:
            matched = next(
                (v for v in available_values if "cash" in v.lower() or "cod" in v.lower()),
                None,
            )
            if matched:
                self.select_by_value(self.PAYMENT_METHOD, matched)
            elif available_values:
                self.select_by_value(self.PAYMENT_METHOD, available_values[0])
            else:
                raise AssertionError("No payment method options found on checkout page.")
        return self

    def confirm_order(self):
        self.click(self.FINISH_BTN)
        return self

    def get_confirmation_message(self) -> str:
        return self.get_text(self.PAYMENT_SUCCESS)
