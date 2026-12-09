# BUG-003: Product sort options other than "Name (A to Z)" cannot be selected

| Field | Value |
|---|---|
| **Bug ID** | BUG-003 |
| **Related Test Case** | TC-PRODUCT-004, TC-PRODUCT-005, TC-PRODUCT-006 |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | problem_user |
| **Severity** | Medium |
| **Priority** | Medium |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
1. Log in as problem_user / secret_sauce.
2. On the Products page, open the sort dropdown.
3. Select "Name (Z to A)".
4. Repeat with "Price (low to high)" and "Price (high to low)".

## Expected Result
The selected sort option is applied and the products are reordered accordingly.

## Actual Result
None of the options can be selected except "Name (A to Z)". the dropdown returns to "Name (A to Z)" and the product order does not change, or an alert appears.

## Impact
Customers cannot sort products by name (Z to A) or by price. They can still browse all products in the default order.

## Evidence
- Screenshot: [BUG-003.png](../screenshots/BUG-003.png)
- Jam recording: https://jam.dev/c/c8c726cd-584b-400c-971e-bfa71fc897b1
