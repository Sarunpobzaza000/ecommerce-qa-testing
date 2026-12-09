# BUG-003: Product sort options other than "Name (A to Z)" cannot be selected

| Field | Value |
|---|---|
| **Bug ID** | BUG-003 |
| **Related Test Case** | TC-PRODUCT-004, TC-PRODUCT-005, TC-PRODUCT-006 |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | problem_user, error_user |
| **Severity** | Medium |
| **Priority** | Medium |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
1. Log in as problem_user or error_user (password: secret_sauce).
2. On the Products page, open the sort dropdown.
3. Select "Name (Z to A)".
4. Repeat with "Price (low to high)" and "Price (high to low)".

## Expected Result
The selected sort option is applied and the products are reordered accordingly.

## Actual Result
**problem_user**
- None of the options can be selected except "Name (A to Z)". The dropdown returns to "Name (A to Z)" and the product order does not change.

**error_user**
- None of the options can be selected except "Name (A to Z)".
- A browser alert appears: "Sorting is broken! This error has been reported to Backtrace."
- After clicking "OK", the dropdown still shows "Name (A to Z)" and the product order does not change.

## Impact
Customers cannot sort products by name (Z to A) or by price. They can still browse all products in the default order.

## Evidence
- Jam recording (problem_user): https://jam.dev/c/c8c726cd-584b-400c-971e-bfa71fc897b1
- Screenshot of the alert (error_user): [BUG-003-error-user.png](../screenshots/BUG-003-error-user.png)
- Jam recording (error_user, the alert is not captured in the recording): https://jam.dev/c/0e0fd04a-36b5-46bb-8e44-aab7c42477ba
