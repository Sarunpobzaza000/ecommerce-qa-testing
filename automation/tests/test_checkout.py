from playwright.sync_api import Page, expect

URL = "https://www.saucedemo.com/"


def test_checkout_001_valid_information(checkout_page: Page):
    page = checkout_page
    expect(page).to_have_url(URL + "checkout-step-one.html")

    page.locator("[data-test='firstName']").fill("Pob")
    page.locator("[data-test='lastName']").fill("Test")
    page.locator("[data-test='postalCode']").fill("10330")
    page.locator("[data-test='continue']").click()

    expect(page).to_have_url(URL + "checkout-step-two.html")


def test_checkout_002_missing_first_name(checkout_page: Page):
    page = checkout_page
    page.locator("[data-test='lastName']").fill("Test")
    page.locator("[data-test='postalCode']").fill("10330")
    page.locator("[data-test='continue']").click()

    expect(page).to_have_url(URL + "checkout-step-one.html")
    expect(page.locator("[data-test='error']")).to_have_text("Error: First Name is required")


def test_checkout_003_missing_last_name(checkout_page: Page):
    page = checkout_page
    page.locator("[data-test='firstName']").fill("Pob")
    page.locator("[data-test='postalCode']").fill("10330")
    page.locator("[data-test='continue']").click()

    expect(page).to_have_url(URL + "checkout-step-one.html")
    expect(page.locator("[data-test='error']")).to_have_text("Error: Last Name is required")


def test_checkout_004_missing_postal_code(checkout_page: Page):
    page = checkout_page
    page.locator("[data-test='firstName']").fill("Pob")
    page.locator("[data-test='lastName']").fill("Test")
    page.locator("[data-test='continue']").click()

    expect(page).to_have_url(URL + "checkout-step-one.html")
    expect(page.locator("[data-test='error']")).to_have_text("Error: Postal Code is required")


def test_checkout_005_overview_totals(overview_page: Page):
    page = overview_page

    # Step 1: product information matches the selected product
    item = page.locator("[data-test='inventory-item']")
    expect(item.locator("[data-test='inventory-item-name']")).to_have_text("Sauce Labs Backpack")
    expect(item.locator("[data-test='item-quantity']")).to_have_text("1")
    expect(item.locator("[data-test='inventory-item-price']")).to_have_text("$29.99")

    # Read the three numbers from the page, e.g. "Item total: $29.99" -> 29.99
    subtotal = float(page.locator("[data-test='subtotal-label']").inner_text().split("$")[1])
    tax = float(page.locator("[data-test='tax-label']").inner_text().split("$")[1])
    total = float(page.locator("[data-test='total-label']").inner_text().split("$")[1])

    # Steps 2-4: check the maths
    assert subtotal == 29.99
    assert tax == round(subtotal * 0.08, 2)
    assert total == round(subtotal + tax, 2)


def test_checkout_006_complete_order(overview_page: Page):
    page = overview_page
    page.locator("[data-test='finish']").click()

    expect(page).to_have_url(URL + "checkout-complete.html")
    expect(page.locator("[data-test='complete-header']")).to_have_text("Thank you for your order!")