from playwright.sync_api import Page, expect

URL = "https://www.saucedemo.com/"


def test_login_001_valid_login(page: Page):
    page.goto(URL)
    page.locator("[data-test='username']").fill("standard_user")
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()
    expect(page).to_have_url(URL + "inventory.html")


def test_login_004_empty_username(page: Page):
    page.goto(URL)
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()
    expect(page.locator("[data-test='error']")).to_contain_text("Username is required")