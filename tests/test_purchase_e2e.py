import pytest


@pytest.mark.smoke
@pytest.mark.p1
def test_full_purchase_flow(logged_in_user, home_page, product_page, cart_page, test_data):
    home_page.load().open_first_product()
    product_page.add_to_cart().go_to_cart()

    cart_page.proceed_step_1()
    cart_page.proceed_step_2()
    cart_page.fill_billing_address(test_data["billing_address"])
    cart_page.proceed_step_3()
    cart_page.select_payment_method("cash-on-delivery")
    cart_page.confirm_order()

    message = cart_page.get_confirmation_message().lower()
    assert "payment was successful" in message or "successful" in message
