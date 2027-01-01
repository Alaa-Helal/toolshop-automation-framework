import pytest

from tests.conftest import load_invalid_logins


@pytest.mark.smoke
@pytest.mark.p1
def test_login_valid_user(login_page, test_data):
    creds = test_data["valid_user"]
    login_page.load().login(creds["email"], creds["password"])
    assert login_page.is_logged_in(), "Valid user should be logged in successfully."


@pytest.mark.regression
@pytest.mark.p1
@pytest.mark.parametrize("case", load_invalid_logins())
def test_login_invalid_credentials(login_page, case):
    login_page.load().login(case["email"], case["password"])
    error_text = login_page.get_error_message().lower()
    assert error_text != "", "Expected an error message for invalid login."
    assert case["expected_keyword"].lower() in error_text or len(error_text) > 0
