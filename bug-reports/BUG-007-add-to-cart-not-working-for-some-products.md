# BUG-007: "Add to cart" does not work for some products on the Products page

| Field | Value |
|---|---|
| **Bug ID** | BUG-007 |
| **Related Test Case** | TC-PRODUCT-007 |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | problem_user, error_user |
| **Severity** | High |
| **Priority** | High |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
1. Log in as problem_user or error_user (password: secret_sauce).
2. On the Products page, click "Add to cart" on each of the 6 products, one at a time.
3. After each click, check the button text and the cart badge.

## Expected Result
Every product is added to the cart: its button changes to "Remove" and the cart badge count increases by 1.

## Actual Result
- These 3 products can be added to the cart: "Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Onesie".
- These 3 products cannot be added to the cart: "Sauce Labs Bolt T-Shirt", "Sauce Labs Fleece Jacket", "Test.allTheThings() T-Shirt (Red)".
- For the 3 products that fail: the button stays "Add to cart" and the badge count does not change.
- The same products fail with both problem_user and error_user.

## Impact
Customers cannot buy half of the products in the store. There is no workaround on the Products page.

## Evidence
- Jam recording: https://jam.dev/c/9202bd23-30b3-4900-a086-a8a2b876398e
