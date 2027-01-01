import pytest


@pytest.mark.smoke
@pytest.mark.p1
def test_product_list_loads(home_page):
    home_page.load()
    assert home_page.get_product_count() > 0, "Product list should not be empty."


@pytest.mark.regression
@pytest.mark.p2
def test_sort_products_by_price_asc(home_page, test_data):
    home_page.load().sort_by(test_data["sort_options"]["price_asc"])
    prices = home_page.get_product_prices()
    assert len(prices) > 0, "Expected products after sorting."
    assert prices == sorted(prices), f"Prices not sorted ascending: {prices}"


@pytest.mark.regression
@pytest.mark.p2
def test_sort_products_by_name_desc(home_page, test_data):
    home_page.load().sort_by(test_data["sort_options"]["name_desc"])
    names = home_page.get_product_names()
    assert len(names) > 0, "Expected products after sorting."
    assert names == sorted(names, key=str.lower, reverse=True)


@pytest.mark.smoke
@pytest.mark.p1
@pytest.mark.parametrize("term", ["Pliers", "Hammer", "Drill"])
def test_search_products(home_page, term):
    home_page.load().search_product(term)
    names = home_page.get_product_names()
    assert len(names) > 0, f"Expected search results for '{term}'."
    assert any(term.lower() in n.lower() for n in names)


@pytest.mark.smoke
@pytest.mark.p2
def test_product_details_page(home_page, product_page):
    home_page.load().open_first_product()
    assert product_page.get_name() != "", "Product name should be displayed."
    assert product_page.get_price() > 0, "Product price should be greater than 0."
    assert product_page.get_description() != "", "Product description should be displayed."
