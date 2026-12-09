# Test Summary Report — SauceDemo Checkout Flow

| Item | Detail |
|---|---|
| **Project** | E-Commerce Checkout Flow — Manual QA Testing |
| **Application Under Test** | [SauceDemo](https://www.saucedemo.com/) |
| **Test Period** | 2026-11-07 to 2026-12-09 |
| **Tester** | Pob |
| **Report Status** | Final (manual testing phase) |

---

## 1. Summary

26 test cases covering login, product catalog, shopping cart, and checkout were executed with three SauceDemo test accounts, for 68 test executions in total.

- With `standard_user`, **all 26 test cases passed**. The core purchase flow works for a normal user.
- With `problem_user` and `error_user`, **11 unique bugs** were found, including **2 Critical bugs that block every order** for the affected accounts.

**Recommendation:** the checkout flow is **not ready for release** for the affected accounts until the 2 Critical and 3 High severity bugs are fixed and re-tested.

## 2. Scope

**Tested**
- Login and error messages
- Product catalog: display, product details, sorting, add and remove
- Shopping cart: product information, remove, Continue Shopping, Checkout, cart updates
- Checkout: information form and validation, order overview totals, order completion

**Not tested**
- Registration, product search, and real payment (not part of SauceDemo)
- Performance, security, and cross-browser testing (Google Chrome only)
- `locked_out_user`, `performance_glitch_user`, and `visual_user` accounts

See the [Test Plan](../test-plan/Test_Plan.md) for the full scope.

## 3. Test Environment

| Item | Detail |
|---|---|
| **URL** | https://www.saucedemo.com/ |
| **OS** | Windows |
| **Browser** | Google Chrome |
| **Test Accounts** | `standard_user`, `problem_user`, `error_user` (password: `secret_sauce`) |
| **Evidence** | Jam.dev recordings and screenshots |

## 4. Results by Test Account

| Test Account | Executed | Passed | Failed | Blocked | Not Run | Pass Rate | Bugs Found |
|---|---|---|---|---|---|---|---|
| `standard_user` | 26 | 26 | 0 | 0 | 0 | 100% | 0 |
| `problem_user` | 21 | 8 | 11 | 2 | 5 | 38% | 7 |
| `error_user` | 21 | 11 | 10 | 0 | 5 | 52% | 7 |
| **Total** | **68** | **45** | **21** | **2** | **10** | **66%** | **11 unique** |

Pass rate = passed ÷ executed × 100%.

"Not run" means TC-LOGIN-002 to TC-LOGIN-006. These tests use invalid or empty credentials, so they never log in as the account and would repeat the `standard_user` result.

"Blocked" means TC-CHECKOUT-005 and TC-CHECKOUT-006 for `problem_user`, which could not be reached because of BUG-005.

Detailed results:
- [Test Cases (standard_user)](../test-cases/Test_Cases.md)
- [problem_user results](Execution_problem_user.md)
- [error_user results](Execution_error_user.md)

## 5. Results by Area

Failed test cases per area (problem_user / error_user):

| Area | Test Cases | standard_user | problem_user | error_user |
|---|---|---|---|---|
| Login | 6 | 0 failed | 0 failed | 0 failed |
| Product Catalog | 8 | 0 failed | 7 failed | 6 failed |
| Shopping Cart | 6 | 0 failed | 1 failed | 1 failed |
| Checkout | 6 | 0 failed | 3 failed, 2 blocked | 3 failed |

The **Product Catalog** has the most defects (7 of 11 bugs). The **Checkout** has the most serious ones (both Critical bugs).

## 6. Bugs Found

| Bug ID | Title | Severity | Area | problem_user | error_user |
|---|---|---|---|---|---|
| [BUG-005](../bug-reports/BUG-005-last-name-input-overwrites-first-name.md) | Typing in "Last Name" overwrites "First Name", so checkout cannot be completed | Critical | Checkout | ✅ | |
| [BUG-011](../bug-reports/BUG-011-finish-button-does-not-work.md) | "Finish" button does not complete the order | Critical | Checkout | | ✅ |
| [BUG-006](../bug-reports/BUG-006-item-not-found-invalid-price.md) | Product details page shows "ITEM NOT FOUND" with invalid price $√-1 | High | Product Catalog | ✅ | |
| [BUG-007](../bug-reports/BUG-007-add-to-cart-not-working-for-some-products.md) | "Add to cart" does not work for 3 of 6 products | High | Product Catalog | ✅ | ✅ |
| [BUG-009](../bug-reports/BUG-009-last-name-field-cannot-be-filled.md) | "Last Name" field does not accept input | High | Checkout | | ✅ |
| [BUG-001](../bug-reports/BUG-001-cart-item-opens-wrong-product.md) | Clicking a product opens a different product's details page | Medium | Product Catalog | ✅ | |
| [BUG-002](../bug-reports/BUG-002-same-image-for-all-products.md) | All products display the same image | Medium | Product Catalog | ✅ | |
| [BUG-003](../bug-reports/BUG-003-sort-options-not-working.md) | Sort options other than "Name (A to Z)" cannot be selected | Medium | Product Catalog | ✅ | ✅ |
| [BUG-008](../bug-reports/BUG-008-product-details-missing-information.md) | Product details page shows only the name and price | Medium | Product Catalog | | ✅ |
| [BUG-010](../bug-reports/BUG-010-checkout-continues-without-last-name.md) | Checkout continues without the required "Last Name" | Medium | Checkout | | ✅ |
| [BUG-004](../bug-reports/BUG-004-cannot-remove-on-products-page.md) | "Remove" on the Products page does not remove the product | Low | Product Catalog | ✅ | ✅ |

### Bugs by severity

| Severity | Count | Bugs |
|---|---|---|
| Critical | 2 | BUG-005, BUG-011 |
| High | 3 | BUG-006, BUG-007, BUG-009 |
| Medium | 5 | BUG-001, BUG-002, BUG-003, BUG-008, BUG-010 |
| Low | 1 | BUG-004 |
| **Total** | **11** | |

3 bugs (BUG-003, BUG-004, BUG-007) occur with both accounts.

## 7. Key Findings

1. **The happy path works.** Every test passed for `standard_user`. Wherever the Checkout Overview page could be reached, the totals were correct (for example, Item total $29.99 + Tax $2.40 = Total $32.39 for one Sauce Labs Backpack, an 8% tax).
2. **No order can be completed with either buggy account.** `problem_user` is stopped at the checkout form (BUG-005), and `error_user` is stopped at the Finish button (BUG-011).
3. **Customers can be shown wrong or broken product information.** BUG-001, BUG-002, BUG-006, and BUG-008 all show the customer something different from the product they chose.
4. **Form validation is inconsistent.** The same "Last Name" field rejects an empty value for `standard_user` and `problem_user`, but `error_user` can continue without it (BUG-010).
5. **Shopping Cart page functions work.** Apart from opening product details (BUG-001, BUG-008), every cart function passed for all accounts.

## 8. Recommendation

The checkout flow should **not be released** for the affected accounts in its current state. Suggested fix order:

1. **Critical — fix first:** BUG-005 and BUG-011. They block all purchases.
2. **High:** BUG-007 (half the products cannot be bought), BUG-009 (customer data cannot be entered), BUG-006 (invalid product and price shown).
3. **Medium:** BUG-001, BUG-002, BUG-003, BUG-008, BUG-010.
4. **Low:** BUG-004 (a workaround exists).

After the fixes, all failed and blocked test cases should be **re-tested**, and the full suite should be run again with `standard_user` as **regression testing**, to confirm that nothing else broke.

## 9. Lessons Learned

### Learning the full software testing process

This was my first complete software testing project. Before it, I really do not know how the process should be. Through this project I learned the whole process step by step, by doing each stage myself:

| Stage | What I did | What I learned |
|---|---|---|
| **1. Planning** | Wrote a Test Plan with scope, environment, test accounts, entry and exit criteria, and risks | Planning starts before any testing: deciding what is in and out of scope keeps the work focused |
| **2. Test design** | Wrote 26 test cases with preconditions, test data, steps, and expected results | A good test case is specific enough for someone else to repeat it and get the same result |
| **3. Test execution** | Ran 68 test executions across 3 accounts and recorded each actual result | Record exactly what is on screen, not what I expect to see. Use PASS, FAIL, BLOCKED, and Not run correctly |
| **4. Bug reporting** | Wrote 11 bug reports with steps to reproduce, severity, priority, and Jam.dev evidence | A bug report must let a developer reproduce the bug without asking me questions |
| **5. Severity and priority** | Rated each bug from Low to Critical | Severity depends on impact on the user: a bug that blocks every order is Critical, a bug with a workaround is Low |
| **6. Test reporting** | Wrote this Test Summary Report with results, findings, and a recommendation | The final report turns test results into a decision that a manager can act on |
| **7. Version control** | Kept every document in Git and GitHub, with a commit after each stage | Small, clear commits make the work traceable and safe |

I also learned the main testing types by using them: **functional**, **positive** and **negative** (valid and invalid input), **exploratory** (free testing that found BUG-001), and the purpose of **regression** testing after bugs are fixed.

### Specific lessons

- **Testing one account is not enough.** `standard_user` passed everything, and all 11 bugs were found only by re-running the same tests with other accounts.
- **Test more than one item.** TC-PRODUCT-007 first passed because the product tried happened to work. Trying all 6 products revealed BUG-007.
- **Separate a bug from its impact.** "Cannot reach the Overview page" was the impact of BUG-005, not a new bug. But "the form accepts an empty Last Name" (BUG-010) was a real, separate bug.
- **Write the exact actual result.** Exact error messages, URLs (such as `inventory-item.html?id=6`), and prices made the bug reports clear and reproducible.
- **Video evidence catches more than screenshots.** Jam.dev recordings captured each bug step by step. A browser alert was the one case a recording missed, and a screenshot covered it.

## 10. Next Steps

- Automate the most important test cases with Python, Playwright, and Pytest: login, add to cart, and complete checkout.
- Run the automated tests on every push with GitHub Actions.
