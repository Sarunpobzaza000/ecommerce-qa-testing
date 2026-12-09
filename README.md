# E-Commerce QA Testing Project

Manual QA testing of the checkout flow on [SauceDemo](https://www.saucedemo.com/), a public practice e-commerce website. The project covers test planning, test case design, test execution, and bug reporting. Test automation is planned as the next phase.

## Project Status

🔄 **In Progress**: bug hunting with SauceDemo test accounts

### Results by test account

| Test Account | Executed | Passed | Failed | Blocked | Not Run | Bugs Found |
|---|---|---|---|---|---|---|
| `standard_user` | 26 / 26 | 26 | 0 | 0 | 0 | 0 |
| `problem_user` | 21 / 26 | 8 | 11 | 2 | 5 | 7 |
| `error_user` | Planned | — | — | — | — | — |

Details: [problem_user execution results](test-execution/Execution_problem_user.md)

### Test cases by area

| Area | Test Cases |
|---|---|
| Login | 6 |
| Product Catalog | 8 |
| Shopping Cart | 6 |
| Checkout | 6 |
| **Total** | **26** |

## Bugs Found

| Bug ID | Title | Severity |
|---|---|---|
| [BUG-001](bug-reports/BUG-001-cart-item-opens-wrong-product.md) | Clicking a product opens a different product's details page | Medium |
| [BUG-002](bug-reports/BUG-002-same-image-for-all-products.md) | All products display the same image | Medium |
| [BUG-003](bug-reports/BUG-003-sort-options-not-working.md) | Product sort options other than "Name (A to Z)" cannot be selected | Medium |
| [BUG-004](bug-reports/BUG-004-cannot-remove-on-products-page.md) | "Remove" button on the Products page does not remove the product | Low |
| [BUG-005](bug-reports/BUG-005-last-name-input-overwrites-first-name.md) | Typing in "Last Name" overwrites "First Name", so checkout cannot be completed | Critical |
| [BUG-006](bug-reports/BUG-006-item-not-found-invalid-price.md) | Product details page shows "ITEM NOT FOUND" with invalid price $√-1 | High |
| [BUG-007](bug-reports/BUG-007-add-to-cart-not-working-for-some-products.md) | "Add to cart" does not work for some products on the Products page | High |

All 7 bugs were found with `problem_user`.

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
├── bug-reports/            # 7 bug reports (BUG-001 to BUG-007)
├── screenshots/            # Test evidence
└── automation/             # Automated tests (planned)
```

## Deliverables

| Deliverable | Status |
|---|---|
| [Test Plan](test-plan/Test_Plan.md) | ✅ Done |
| [Test Cases](test-cases/Test_Cases.md) | ✅ Done (26 cases) |
| Test Execution | 🔄 In progress (standard_user and problem_user done, error_user next) |
| Bug Reports | 🔄 In progress (7 bugs reported) |
| Test Summary Report | ⏳ Planned |
| Automated Tests | ⏳ Planned |

## Tools

- **Testing:** Google Chrome, manual testing
- **Documentation:** VS Code, Markdown
- **Version control:** Git, GitHub
- **Planned automation:** Python, Playwright, Pytest

## What I Learned

_To be completed at the end of the project._
