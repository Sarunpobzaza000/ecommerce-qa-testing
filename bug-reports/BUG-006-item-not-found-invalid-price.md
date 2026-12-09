# BUG-006: Product details page shows "ITEM NOT FOUND" with invalid price $√-1

| Field | Value |
|---|---|
| **Bug ID** | BUG-006 |
| **Related Test Case** | TC-PRODUCT-002 |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | problem_user |
| **Severity** | High |
| **Priority** | High |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
1. Log in as problem_user / secret_sauce.
2. On the Products page, click the product name "Sauce Labs Fleece Jacket".

## Expected Result
The details page for "Sauce Labs Fleece Jacket" is displayed with its correct name, description, price, and image.

## Actual Result
A details page is displayed with:
- Name: "ITEM NOT FOUND"
- Description: placeholder text ("We're sorry, but your call could not be completed as dialled…")
- Price: "$√-1"
- An "Add to cart" button is still shown.

URL: https://www.saucedemo.com/inventory-item.html?id=6

After clicking "Add to cart": The product can add to cart and the badge count changes to "1", But in cart page does not show any products.

## Impact
Customers see an error page with an impossible price but are still offered "Add to cart" for an item that does not exist.

## Evidence
- Screenshot: [BUG-006.png](../screenshots/BUG-006.png)
- Jam recording: https://jam.dev/c/5a40af7c-d1f4-4f0a-99cc-6a14fef16ae1
