import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.catalog_page import CatalogPage

@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)

@pytest.fixture
def catalog_page(page: Page) -> CatalogPage:
    return CatalogPage(page)