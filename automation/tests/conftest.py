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


@pytest.fixture
def checkout_page(logged_in_page: Page) -> Page:
    """Precondition: a product is in the cart and the user is on the Checkout page."""
    page = logged_in_page
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='shopping-cart-link']").click()
    page.locator("[data-test='checkout']").click()
    return page


@pytest.fixture
def overview_page(checkout_page: Page) -> Page:
    """Precondition: checkout information is entered and the user is on the Overview page."""
    page = checkout_page
    page.locator("[data-test='firstName']").fill("Pob")
    page.locator("[data-test='lastName']").fill("Test")
    page.locator("[data-test='postalCode']").fill("10330")
    page.locator("[data-test='continue']").click()
    return page