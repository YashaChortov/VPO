from pages.base_page import BasePage
from playwright.sync_api import expect

class LoginPage(BasePage):
    USERNAME_INPUT = "#id_username"
    PASSWORD_INPUT = "#id_password"
    SUBMIT_BUTTON = "button[type='submit']"
    ERROR_MESSAGE = ".errorlist, .alert-danger"

    def login(self, username: str, password: str):
        self.navigate("/login/")
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)

    def expect_login_error(self):
        expect(self.page.locator(self.ERROR_MESSAGE)).to_be_visible()