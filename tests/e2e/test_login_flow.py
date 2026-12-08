import pytest
from playwright.sync_api import expect

@pytest.mark.e2e
def test_login_page_opens(login_page):
    login_page.navigate("/login/")
    login_page.expect_visible("#id_username")
    login_page.expect_visible("#id_password")

@pytest.mark.e2e
def test_login_with_invalid_credentials(login_page):
    login_page.login("wronguser", "wrongpass")
    login_page.expect_login_error()

@pytest.mark.e2e
def test_catalog_loads(catalog_page):
    catalog_page.navigate_to_catalog()
    catalog_page.expect_catalog_loaded()

@pytest.mark.e2e
def test_logo_leads_to_home(page):
    page.goto("http://127.0.0.1:8000/login/")
    page.locator("nav a.navbar-brand, header a").first.click()
    expect(page).to_have_url("http://127.0.0.1:8000/")