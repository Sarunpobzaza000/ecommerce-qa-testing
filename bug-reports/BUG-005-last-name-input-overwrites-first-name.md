# BUG-005: Typing in "Last Name" overwrites "First Name", so checkout cannot be completed

| Field | Value |
|---|---|
| **Bug ID** | BUG-005 |
| **Related Test Case** | TC-CHECKOUT-001, TC-CHECKOUT-003 (blocks TC-CHECKOUT-005, TC-CHECKOUT-006) |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | problem_user |
| **Severity** | Critical |
| **Priority** | High |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
1. Log in as problem_user / secret_sauce.
2. Add any product to the cart, open the cart, and click "Checkout".
3. In "First Name", type "Pob".
4. Click "Last Name" and type "Test".
5. Enter a postal code, for example "10330".
6. Click "Continue".

## Expected Result
- "First Name" shows "Pob" and "Last Name" shows "Test".
- The user is navigated to the Checkout: Overview page.

## Actual Result
- Characters typed into "Last Name" appear in "First Name" instead and replace the text already typed there.
- "Last Name" stays empty, so "Error: Last Name is required" is displayed after clicking "Continue". <Confirm the exact error message you saw.>
- The user cannot reach the Checkout: Overview page.

## Impact
No order can be completed. This blocks the main purchase flow, so TC-CHECKOUT-005 and TC-CHECKOUT-006 could not be executed for problem_user.

## Evidence
- Screenshot: [BUG-005.png](../screenshots/BUG-005.png)
- Jam recording (input overwritten): https://jam.dev/c/11f8f44c-d567-41ea-92d8-27a36cecf973
- Jam recording (checkout blocked): https://jam.dev/c/ec9e7e59-6a8f-409d-bebe-6761b3ab551d
