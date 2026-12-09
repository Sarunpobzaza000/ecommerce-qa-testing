# BUG-010: Checkout continues to the Overview page without the required "Last Name"

| Field | Value |
|---|---|
| **Bug ID** | BUG-010 |
| **Related Test Case** | TC-CHECKOUT-003 |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | error_user |
| **Severity** | Medium |
| **Priority** | High |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
1. Log in as error_user / secret_sauce.
2. Add "Sauce Labs Backpack" to the cart, open the cart, and click "Checkout".
3. Enter "Pob" in "First Name" and "10330" in "Postal Code". Leave "Last Name" empty.
4. Click "Continue".

## Expected Result
The form is rejected and "Error: Last Name is required" is displayed, as it is for standard_user.

## Actual Result
No error is displayed. The user is navigated to the Checkout: Overview page without a last name.

## Impact
The required-field check for "Last Name" is skipped, so orders can be submitted with missing customer information.

## Note
This is a separate bug from BUG-009. BUG-009 is that the field cannot be filled; BUG-010 is that the form does not check that the field is empty.

## Evidence
- Jam recording: https://jam.dev/c/812d8a5e-dea2-4e25-adf1-468555f8581b
