# BUG-008: Product details page shows only the name and price

| Field | Value |
|---|---|
| **Bug ID** | BUG-008 |
| **Related Test Case** | TC-PRODUCT-002, TC-CART-006 |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | error_user |
| **Severity** | Medium |
| **Priority** | Medium |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
1. Log in as error_user / secret_sauce.
2. On the Products page, check that each product shows its name, description, price, and image.
3. Click any product name to open its details page.

## Expected Result
The details page shows the product's name, description, price, and image, matching the Products page.

## Actual Result
- The Products page displays each product's name, description, price, and image correctly.
- The product details page shows only the name and price. The description is missing.

## Impact
Customers cannot read the product description or see the product image before buying.

## Evidence
- Jam recording: https://jam.dev/c/db2f0e20-3549-4657-ae14-e1b2fd783d13
