# BUG-009: "Last Name" field on the checkout form does not accept input

| Field | Value |
|---|---|
| **Bug ID** | BUG-009 |
| **Related Test Case** | TC-CHECKOUT-001 |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | error_user |
| **Severity** | High |
| **Priority** | High |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
1. Log in as error_user / secret_sauce.
2. Add "Sauce Labs Backpack" to the cart, open the cart, and click "Checkout".
3. In "First Name", type "Pob".
4. Click "Last Name" and type "Test".
5. In "Postal Code", type "10330".

## Expected Result
All three fields show the text that was typed.

## Actual Result
- "First Name" and "Postal Code" accept input normally.
- "Last Name" stays empty. Nothing typed into it appears.

## Impact
Customers cannot enter their last name, so orders are placed with incomplete customer information.

## Evidence
- Jam recording: https://jam.dev/c/4973a7a0-d514-417a-8e01-bae9edf3a4d3
