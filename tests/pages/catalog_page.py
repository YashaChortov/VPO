from pages.base_page import BasePage
from playwright.sync_api import expect

class CatalogPage(BasePage):
    PRODUCT_CARD = ".product-card, .card"
    PRODUCT_LINK = ".product-card a, .card a"

    def navigate_to_catalog(self):
        self.navigate("/")

    def expect_catalog_loaded(self):
        expect(self.page.locator(self.PRODUCT_CARD).first).to_be_visible()

    def click_first_product(self):
        self.page.locator(self.PRODUCT_LINK).first.click()