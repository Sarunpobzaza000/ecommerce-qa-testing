# BUG-011: "Finish" button on the Checkout Overview page does not complete the order

| Field | Value |
|---|---|
| **Bug ID** | BUG-011 |
| **Related Test Case** | TC-CHECKOUT-006 |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | error_user |
| **Severity** | Critical |
| **Priority** | High |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
1. Log in as error_user / secret_sauce.
2. Add "Sauce Labs Backpack" to the cart, open the cart, and click "Checkout".
3. Fill in the checkout form and click "Continue".
4. On the Checkout: Overview page, click "Finish".

## Expected Result
The Checkout Complete page is displayed with "Thank you for your order!".

## Actual Result
Clicking "Finish" does nothing. The user stays on the Checkout: Overview page and the order is not completed.

## Impact
No order can be completed. This blocks the main purchase flow for error_user.

## Evidence
- Jam recording: https://jam.dev/c/4023c858-766c-4641-8867-3d2c5d8572ff
