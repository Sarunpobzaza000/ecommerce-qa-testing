# Test Execution — problem_user

| Item | Detail |
|---|---|
| **Test Account** | problem_user / secret_sauce |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Execution Date** | 2026-11-09 |
| **Tester** | Pob |

## Summary

| Status | Count |
|---|---|
| PASS | 8 |
| FAIL | 11 |
| BLOCKED | 2 |
| Not run (not account-specific) | 5 |
| **Total** | **26** |

**7 bugs found** (1 Critical, 2 High, 3 Medium, 1 Low).

## Results

### 1. Login

| Test Case | Status | Bug ID | Note |
|---|---|---|---|
| TC-LOGIN-001 | PASS | — | Logged in successfully as problem_user |
| TC-LOGIN-002 | Not run | — | Uses an invalid username; not specific to problem_user |
| TC-LOGIN-003 | Not run | — | Uses an invalid password; not specific to problem_user |
| TC-LOGIN-004 | Not run | — | Empty username; not specific to problem_user |
| TC-LOGIN-005 | Not run | — | Empty password; not specific to problem_user |
| TC-LOGIN-006 | Not run | — | Both fields empty; not specific to problem_user |

### 2. Product Catalog

| Test Case | Status | Bug ID | Note |
|---|---|---|---|
| TC-PRODUCT-001 | FAIL | BUG-002 | All products show the same dog image |
| TC-PRODUCT-002 | FAIL | BUG-001, BUG-006 | Opens a different product's details; one product shows "ITEM NOT FOUND" with price $√-1 |
| TC-PRODUCT-003 | PASS | — | Products are shown in A to Z order (default) |
| TC-PRODUCT-004 | FAIL | BUG-003 | "Name (Z to A)" cannot be selected |
| TC-PRODUCT-005 | FAIL | BUG-003 | "Price (low to high)" cannot be selected |
| TC-PRODUCT-006 | FAIL | BUG-003 | "Price (high to low)" cannot be selected |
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
| TC-CART-006 | FAIL | BUG-001 | Clicking "Sauce Labs Backpack" opened "Sauce Labs Fleece Jacket" |

### 4. Checkout

| Test Case | Status | Bug ID | Note |
|---|---|---|---|
| TC-CHECKOUT-001 | FAIL | BUG-005 | Typing in Last Name overwrites First Name; cannot continue |
| TC-CHECKOUT-002 | FAIL | BUG-005 | Text typed into Last Name appears in First Name, so the "First Name is required" check cannot be verified |
| TC-CHECKOUT-003 | PASS | — | "Error: Last Name is required" was displayed |
| TC-CHECKOUT-004 | FAIL | BUG-005 | Last Name text goes into First Name, so the "Postal Code is required" check cannot be verified on its own |
| TC-CHECKOUT-005 | BLOCKED | BUG-005 | Checkout Overview cannot be reached |
| TC-CHECKOUT-006 | BLOCKED | BUG-005 | Order cannot be completed |

## Bugs Found

| Bug ID | Title | Severity |
|---|---|---|
| BUG-001 | Clicking a product opens a different product's details page | Medium |
| BUG-002 | All products display the same image | Medium |
| BUG-003 | Product sort options other than "Name (A to Z)" cannot be selected | Medium |
| BUG-004 | "Remove" button on the Products page does not remove the product | Low |
| BUG-005 | Typing in "Last Name" overwrites "First Name", so checkout cannot be completed | Critical |
| BUG-006 | Product details page shows "ITEM NOT FOUND" with invalid price $√-1 | High |
| BUG-007 | "Add to cart" does not work for some products on the Products page | High |
