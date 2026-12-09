# BUG-004: "Remove" button on the Products page does not remove the product

| Field | Value |
|---|---|
| **Bug ID** | BUG-004 |
| **Related Test Case** | TC-PRODUCT-008 |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | problem_user |
| **Severity** | Low |
| **Priority** | Medium |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
1. Log in as problem_user / secret_sauce.
2. On the Products page, click "Add to cart" on "<product name>".
3. Click the "Remove" button on the same product.

## Expected Result
The product is removed from the cart, the button changes back to "Add to cart", and the cart badge count decreases.

## Actual Result
The product is not removed. <Describe what you saw: the button stays as "Remove", the badge count does not change.>
The same product can be removed successfully from the Shopping Cart page.

## Impact
Customers cannot remove products from the Products page. Workaround: remove the product from the Shopping Cart page.

## Evidence
- Screenshot: [BUG-004.png](../screenshots/BUG-004.png)
- Jam recording: https://jam.dev/c/1dbd11d5-2b57-429b-9397-efc8b8cba087
