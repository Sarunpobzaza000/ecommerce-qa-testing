import pytest
from playwright.sync_api import Page

URL = "https://www.saucedemo.com/"


@pytest.fixture
def logged_in_page(page: Page) -> Page:
    """Precondition: user is logged in as standard_user and is on the Products page."""
    page.goto(URL)
    page.locator("[data-test='username']").fill("standard_user")
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()
    return page