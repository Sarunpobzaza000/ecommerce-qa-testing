# BUG-004: "Remove" button on the Products page does not remove the product

| Field | Value |
|---|---|
| **Bug ID** | BUG-004 |
| **Related Test Case** | TC-PRODUCT-008 |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | problem_user, error_user |
| **Severity** | Low |
| **Priority** | Medium |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
1. Log in as problem_user or error_user (password: secret_sauce).
2. On the Products page, click "Add to cart" on "Sauce Labs Backpack".
3. Click the "Remove" button on the same product.

## Expected Result
The product is removed from the cart, the button changes back to "Add to cart", and the cart badge count decreases.

## Actual Result
- After clicking "Add to cart", the button changes to "Remove" and the cart badge shows "1".
- After clicking "Remove", the product is not removed: the button still shows "Remove" and the cart badge still shows "1".
- The same product can be removed successfully from the Shopping Cart page.
- The same behavior happens with both problem_user and error_user.

## Impact
Customers cannot remove products from the Products page. Workaround: remove the product from the Shopping Cart page.

## Evidence
- Jam recording: https://jam.dev/c/1dbd11d5-2b57-429b-9397-efc8b8cba087
