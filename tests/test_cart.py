import pytest


@pytest.mark.smoke
@pytest.mark.p1
def test_add_product_to_cart(home_page, product_page):
    home_page.load().open_first_product()
    product_page.add_to_cart()
    assert home_page.get_cart_badge_count() >= 1, "Cart badge should show at least 1 item."


@pytest.mark.regression
@pytest.mark.p1
def test_cart_displays_added_product(home_page, product_page, cart_page):
    home_page.load().open_first_product()
    expected_name = product_page.get_name()
    product_page.add_to_cart().go_to_cart()
    titles = cart_page.get_item_titles()
    assert any(expected_name.lower() in t.lower() for t in titles)


@pytest.mark.regression
@pytest.mark.p1
def test_cart_total_matches_product_price(home_page, product_page, cart_page):
    home_page.load().open_first_product()
    unit_price = product_page.get_price()
    product_page.add_to_cart().go_to_cart()
    total = cart_page.get_cart_total()
    assert total == pytest.approx(unit_price, rel=0.01)


@pytest.mark.regression
@pytest.mark.p2
def test_change_cart_quantity_updates_total(home_page, product_page, cart_page):
    home_page.load().open_first_product()
    unit_price = product_page.get_price()
    product_page.add_to_cart().go_to_cart()
    cart_page.change_first_item_quantity(3)
    assert cart_page.get_first_item_quantity() == 3
    assert cart_page.get_cart_total() >= unit_price * 2.9


@pytest.mark.regression
@pytest.mark.p3
def test_remove_item_from_cart(home_page, product_page, cart_page):
    home_page.load().open_first_product()
    product_page.add_to_cart().go_to_cart()
    cart_page.remove_first_item()
    assert home_page.get_cart_badge_count() == 0
