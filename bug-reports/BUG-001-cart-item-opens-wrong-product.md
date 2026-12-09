# BUG-001: Clicking a product opens a different product's details page

| Field | Value |
|---|---|
| **Bug ID** | BUG-001 |
| **Related Test Case** | TC-PRODUCT-002, TC-CART-006 |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | problem_user |
| **Severity** | Medium |
| **Priority** | Medium |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
**From the Shopping Cart page**
1. Log in as problem_user / secret_sauce.
2. Click "Add to cart" on Sauce Labs Backpack.
3. Open the shopping cart.
4. Click the product name "Sauce Labs Backpack".

**From the Products page**
1. Log in as problem_user / secret_sauce.
2. Click the product name "Sauce Labs Backpack".

## Expected Result
The details page of the clicked product is displayed, with the same name, description, price, and image.

## Actual Result
- From the Shopping Cart page: clicking "Sauce Labs Backpack" displays the details page for "Sauce Labs Fleece Jacket".
- From the Products page: clicking "Sauce Labs Backpack" displays the details page for "Sauce Labs Fleece Jacket".

## Impact
Customers see information about the wrong product and may buy something they did not intend to.

## Evidence
- Jam recording (Shopping Cart page): https://jam.dev/c/be0c5a09-e1bf-4f7b-8083-d255e230d7a3
- Jam recording (Products page): https://jam.dev/c/5a40af7c-d1f4-4f0a-99cc-6a14fef16ae1
