import pytest
from pages.playwright.login_page import LoginPage
from utils.config import Config

pytestmark = pytest.mark.playwright

@pytest.mark.parametrize(
    "username,password,expected_message",
    [
        (Config.VALID_USERNAME, Config.VALID_PASSWORD, "You logged into a secure area!"),
        (Config.VALID_USERNAME, Config.INVALID_PASSWORD, "Your password is invalid!"),
        (Config.VALID_USERNAME, Config.VALID_PASSWORD, "WRONG MESSAGE"),
    ],
    ids=[
        "valid_credentials",
        "invalid_password",
        "Failed message",
    ],
)
def test_login_variations(page, username, password, expected_message):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login(username, password)

    login_page.assert_flash_contains(expected_message)
