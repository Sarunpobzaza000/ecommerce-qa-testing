from playwright.sync_api import Page, expect

URL = "https://www.saucedemo.com/"


def test_cart_001_product_info_quantity_price(logged_in_page: Page):
    page = logged_in_page
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='shopping-cart-link']").click()

    item = page.locator("[data-test='inventory-item']")
    expect(item).to_have_count(1)
    expect(item.locator("[data-test='inventory-item-name']")).to_have_text("Sauce Labs Backpack")
    expect(item.locator("[data-test='item-quantity']")).to_have_text("1")
    expect(item.locator("[data-test='inventory-item-price']")).to_have_text("$29.99")


def test_cart_002_remove_product(logged_in_page: Page):
    page = logged_in_page
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='shopping-cart-link']").click()

    page.locator("[data-test='remove-sauce-labs-backpack']").click()
    expect(page.locator("[data-test='inventory-item']")).to_have_count(0)
    expect(page.locator("[data-test='shopping-cart-badge']")).not_to_be_visible()


def test_cart_003_continue_shopping(logged_in_page: Page):
    page = logged_in_page
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='shopping-cart-link']").click()

    page.locator("[data-test='continue-shopping']").click()
    expect(page).to_have_url(URL + "inventory.html")


def test_cart_004_proceed_to_checkout(logged_in_page: Page):
    page = logged_in_page
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='shopping-cart-link']").click()

    page.locator("[data-test='checkout']").click()
    expect(page).to_have_url(URL + "checkout-step-one.html")


def test_cart_005_cart_updates(logged_in_page: Page):
    page = logged_in_page
    names = page.locator("[data-test='inventory-item-name']")

    # Steps 1-2: add Product A and check it is in the cart
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='shopping-cart-link']").click()
    expect(names).to_have_text(["Sauce Labs Backpack"])

    # Steps 3-5: go back, add Product B, check both are in the cart
    page.locator("[data-test='continue-shopping']").click()
    page.locator("[data-test='add-to-cart-sauce-labs-bike-light']").click()
    page.locator("[data-test='shopping-cart-link']").click()
    expect(names).to_have_text(["Sauce Labs Backpack", "Sauce Labs Bike Light"])

    # Steps 6-7: remove Product A, check only Product B remains
    page.locator("[data-test='remove-sauce-labs-backpack']").click()
    expect(names).to_have_text(["Sauce Labs Bike Light"])


def test_cart_006_view_product_details_from_cart(logged_in_page: Page):
    page = logged_in_page
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    page.locator("[data-test='shopping-cart-link']").click()
    expect(page).to_have_url(URL + "cart.html") 
    
    # Step 2: click the product name in the cart
    # Scope to the cart list: the SPA updates the URL before the inventory
    # page is replaced, so an unscoped locator can match all 6 products.
    page.locator("[data-test='cart-list'] [data-test='inventory-item-name']").click()

    # Step 3: the details page of the same product is displayed
    expect(page).to_have_url(URL + "inventory-item.html?id=4")
    expect(page.locator("[data-test='inventory-item-name']")).to_have_text("Sauce Labs Backpack")
    expect(page.locator("[data-test='inventory-item-desc']")).to_contain_text("carry.allTheThings()")
    expect(page.locator("[data-test='inventory-item-price']")).to_have_text("$29.99")
    expect(page.locator("[data-test='item-sauce-labs-backpack-img']")).to_be_visible()
    