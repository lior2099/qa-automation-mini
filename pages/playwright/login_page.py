from utils.config import Config

URL = f"{Config.BASE_URL}/login"


class LoginPage:
    URL = "https://the-internet.herokuapp.com/login"

    def __init__(self, page):
        self.page = page

        # Locators
        self.username_input = page.locator("#username")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("button[type='submit']")
        self.flash_message = page.locator("#flash")

    def open(self):
        self.page.goto(self.URL)

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def get_flash_text(self):
        return self.flash_message.inner_text()

    def assert_flash_contains(self, expected_substring):
        # Helper for readable assertions from tests
        assert self.flash_message.is_visible()
        assert expected_substring in self.get_flash_text()
