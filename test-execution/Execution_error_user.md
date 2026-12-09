# Test Execution — error_user

| Item | Detail |
|---|---|
| **Test Account** | error_user / secret_sauce |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Execution Date** | 2026-12-09 |
| **Tester** | Pob |

## Summary

| Status | Count |
|---|---|
| PASS | 11 |
| FAIL | 10 |
| BLOCKED | 0 |
| Not run (not account-specific) | 5 |
| **Total** | **26** |

**7 bugs found** (1 Critical, 2 High, 3 Medium, 1 Low). 3 of them also occur with problem_user.

## Results

### 1. Login

| Test Case | Status | Bug ID | Note |
|---|---|---|---|
| TC-LOGIN-001 | PASS | — | Logged in successfully as error_user |
| TC-LOGIN-002 | Not run | — | Uses an invalid username; not specific to error_user |
| TC-LOGIN-003 | Not run | — | Uses an invalid password; not specific to error_user |
| TC-LOGIN-004 | Not run | — | Empty username; not specific to error_user |
| TC-LOGIN-005 | Not run | — | Empty password; not specific to error_user |
| TC-LOGIN-006 | Not run | — | Both fields empty; not specific to error_user |

### 2. Product Catalog

| Test Case | Status | Bug ID | Note |
|---|---|---|---|
| TC-PRODUCT-001 | PASS | — | Name, description, price, and image displayed correctly |
| TC-PRODUCT-002 | FAIL | BUG-008 | Details page shows only name and price; description and image missing |
| TC-PRODUCT-003 | PASS | — | Products are shown in A to Z order (default) |
| TC-PRODUCT-004 | FAIL | BUG-003 | Alert "Sorting is broken!"; order does not change |
| TC-PRODUCT-005 | FAIL | BUG-003 | Alert "Sorting is broken!"; order does not change |
| TC-PRODUCT-006 | FAIL | BUG-003 | Alert "Sorting is broken!"; order does not change |
| TC-PRODUCT-007 | FAIL | BUG-007 | Only 3 of 6 products can be added to the cart |
| TC-PRODUCT-008 | FAIL | BUG-004 | "Remove" on the Products page does not remove the product |

### 3. Shopping Cart

| Test Case | Status | Bug ID | Note |
|---|---|---|---|
| TC-CART-001 | PASS | — | Product information, quantity, and price matched |
| TC-CART-002 | PASS | — | Product removed from the Shopping Cart page |
| TC-CART-003 | PASS | — | Continue Shopping returned to the Products page |
| TC-CART-004 | PASS | — | Checkout button opened the Checkout page |
| TC-CART-005 | PASS | — | Cart updated correctly when adding and removing in the cart |
| TC-CART-006 | FAIL | BUG-008 | Correct product opens, but its details page shows only name and price |

### 4. Checkout

| Test Case | Status | Bug ID | Note |
|---|---|---|---|
| TC-CHECKOUT-001 | FAIL | BUG-009 | Last Name cannot be filled |
| TC-CHECKOUT-002 | PASS | — | "Error: First Name is required" was displayed |
| TC-CHECKOUT-003 | FAIL | BUG-010 | No error shown; user reaches Overview without Last Name |
| TC-CHECKOUT-004 | PASS | — | "Error: Postal Code is required" was displayed |
| TC-CHECKOUT-005 | PASS | — | Item total $29.99, Tax $2.40, Total $32.39 for one Sauce Labs Backpack |
| TC-CHECKOUT-006 | FAIL | BUG-011 | "Finish" does nothing; order cannot be completed |

## Bugs Found with error_user

| Bug ID | Title | Severity | Also in problem_user? |
|---|---|---|---|
| BUG-003 | Product sort options other than "Name (A to Z)" cannot be selected | Medium | Yes |
| BUG-004 | "Remove" button on the Products page does not remove the product | Low | Yes |
| BUG-007 | "Add to cart" does not work for some products on the Products page | High | Yes |
| BUG-008 | Product details page shows only the name and price | Medium | No |
| BUG-009 | "Last Name" field on the checkout form does not accept input | High | No |
| BUG-010 | Checkout continues to the Overview page without the required "Last Name" | Medium | No |
| BUG-011 | "Finish" button on the Checkout Overview page does not complete the order | Critical | No |
