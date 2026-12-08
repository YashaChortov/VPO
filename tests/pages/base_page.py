from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, path: str = "/"):
        self.page.goto(f"http://127.0.0.1:8000{path}")

    def click(self, selector: str):
        self.page.locator(selector).click()

    def fill(self, selector: str, text: str):
        self.page.locator(selector).fill(text)

    def expect_visible(self, selector: str, timeout: int = 5000):
        expect(self.page.locator(selector)).to_be_visible(timeout=timeout)