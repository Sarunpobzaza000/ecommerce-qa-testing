# E-Commerce QA Testing Project

Manual QA testing of the checkout flow on [SauceDemo](https://www.saucedemo.com/), a public practice e-commerce website. The project covers test planning, test case design, test execution, and bug reporting. Test automation is planned as the next phase.

## Project Status

✅ **Manual testing complete** (see the [Test Summary Report](test-execution/Test_Summary_Report.md)) · 🔄 Test automation next

### Results by test account

| Test Account | Executed | Passed | Failed | Blocked | Not Run | Bugs Found |
|---|---|---|---|---|---|---|
| `standard_user` | 26 / 26 | 26 | 0 | 0 | 0 | 0 |
| `problem_user` | 21 / 26 | 8 | 11 | 2 | 5 | 7 |
| `error_user` | 21 / 26 | 11 | 10 | 0 | 5 | 7 |

Details: [problem_user results](test-execution/Execution_problem_user.md) · [error_user results](test-execution/Execution_error_user.md)

### Test cases by area

| Area | Test Cases |
|---|---|
| Login | 6 |
| Product Catalog | 8 |
| Shopping Cart | 6 |
| Checkout | 6 |
| **Total** | **26** |

## Bugs Found

**11 unique bugs**: 2 Critical, 3 High, 5 Medium, 1 Low.

| Bug ID | Title | Severity | problem_user | error_user |
|---|---|---|---|---|
| [BUG-001](bug-reports/BUG-001-cart-item-opens-wrong-product.md) | Clicking a product opens a different product's details page | Medium | ✅ | |
| [BUG-002](bug-reports/BUG-002-same-image-for-all-products.md) | All products display the same image | Medium | ✅ | |
| [BUG-003](bug-reports/BUG-003-sort-options-not-working.md) | Product sort options other than "Name (A to Z)" cannot be selected | Medium | ✅ | ✅ |
| [BUG-004](bug-reports/BUG-004-cannot-remove-on-products-page.md) | "Remove" button on the Products page does not remove the product | Low | ✅ | ✅ |
| [BUG-005](bug-reports/BUG-005-last-name-input-overwrites-first-name.md) | Typing in "Last Name" overwrites "First Name", so checkout cannot be completed | Critical | ✅ | |
| [BUG-006](bug-reports/BUG-006-item-not-found-invalid-price.md) | Product details page shows "ITEM NOT FOUND" with invalid price $√-1 | High | ✅ | |
| [BUG-007](bug-reports/BUG-007-add-to-cart-not-working-for-some-products.md) | "Add to cart" does not work for some products on the Products page | High | ✅ | ✅ |
| [BUG-008](bug-reports/BUG-008-product-details-missing-information.md) | Product details page shows only the name and price | Medium | | ✅ |
| [BUG-009](bug-reports/BUG-009-last-name-field-cannot-be-filled.md) | "Last Name" field on the checkout form does not accept input | High | | ✅ |
| [BUG-010](bug-reports/BUG-010-checkout-continues-without-last-name.md) | Checkout continues to the Overview page without the required "Last Name" | Medium | | ✅ |
| [BUG-011](bug-reports/BUG-011-finish-button-does-not-work.md) | "Finish" button on the Checkout Overview page does not complete the order | Critical | | ✅ |

## Testing Scope

**In scope**
- Login and error handling
- Product catalog: display, details, and sorting
- Shopping cart: add, remove, quantity, and price
- Checkout: information form, validation, order overview, and order completion

**Out of scope**
- Registration, product search, and real payment processing (these features are not part of SauceDemo)
- Performance, security, and cross-browser testing

See the full [Test Plan](test-plan/Test_Plan.md) for details.

## Testing Approach

- Functional testing
- Positive and negative testing
- Boundary testing
- Exploratory testing
- Regression testing

## Test Environment

| Item | Detail |
|---|---|
| Application | https://www.saucedemo.com/ |
| OS | Windows |
| Browser | Google Chrome |
| Test Accounts | `standard_user` (functional testing), `problem_user` and `error_user` (bug finding) |

## Project Structure

```
ecommerce-qa-testing/
├── README.md
├── test-plan/
│   └── Test_Plan.md        # Scope, approach, environment, criteria, risks
├── test-cases/
│   └── Test_Cases.md       # 26 test cases with results
├── test-execution/         # Results per test account and notes
├── bug-reports/            # 11 bug reports (BUG-001 to BUG-011)
├── screenshots/            # Test evidence
└── automation/             # Automated tests (planned)
```

## Deliverables

| Deliverable | Status |
|---|---|
| [Test Plan](test-plan/Test_Plan.md) | ✅ Done |
| [Test Cases](test-cases/Test_Cases.md) | ✅ Done (26 cases) |
| Test Execution | ✅ Done for standard_user, problem_user, and error_user |
| Bug Reports | ✅ Done (11 bugs reported) |
| [Test Summary Report](test-execution/Test_Summary_Report.md) | ✅ Done |
| Automated Tests | ⏳ Planned |

## Tools

- **Testing:** Google Chrome, manual testing
- **Documentation:** VS Code, Markdown
- **Version control:** Git, GitHub
- **Planned automation:** Python, Playwright, Pytest

## What I Learned

_To be completed at the end of the project._
