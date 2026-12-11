# E-Commerce QA Testing Project

![Tests](https://github.com/Sarunpobzaza000/ecommerce-qa-testing/actions/workflows/tests.yml/badge.svg)

Manual QA testing of the checkout flow on [SauceDemo](https://www.saucedemo.com/), a public practice e-commerce website. The project covers test planning, test case design, manual test execution, bug reporting, and automated regression testing with Python, Playwright, and Pytest, run on every push with GitHub Actions.

## Project Status

✅ **Manual testing complete** (see the [Test Summary Report](test-execution/Test_Summary_Report.md)) · ✅ **18 automated tests** running in CI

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

## Automated Tests

The 18 test cases for login, shopping cart, and checkout are automated with **Python**, **Playwright**, and **Pytest**. They run as regression tests with `standard_user`, so every test is expected to pass.

| Area | Test Cases | Automated | Test File |
|---|---|---|---|
| Login | 6 | 6 (TC-LOGIN-001 to 006) | [`test_login.py`](automation/tests/test_login.py) |
| Product Catalog | 8 | 0 (manual only) | — |
| Shopping Cart | 6 | 6 (TC-CART-001 to 006) | [`test_cart.py`](automation/tests/test_cart.py) |
| Checkout | 6 | 6 (TC-CHECKOUT-001 to 006) | [`test_checkout.py`](automation/tests/test_checkout.py) |
| **Total** | **26** | **18** | |

Each automated test is named after its manual test case (for example, `test_checkout_006_complete_order` is TC-CHECKOUT-006), so the code can be matched to [Test_Cases.md](test-cases/Test_Cases.md).

### How the tests are built

- **Fixtures for preconditions** ([`conftest.py`](automation/tests/conftest.py)): each test starts from the page its test case requires, without repeating setup steps.

  ```
  page → logged_in_page → checkout_page → overview_page
         (logs in)        (adds a product,  (fills the form,
                           opens checkout)   clicks Continue)
  ```
- **Stable locators**: elements are found by their `data-test` attributes, not by text or layout.
- **Full expected results**: negative tests check both that the user stays on the page and that the exact error message is shown.
- **Calculated checks**: TC-CHECKOUT-005 reads the subtotal, tax, and total from the page and verifies the 8% tax and the sum.
- **Waiting for content**: locators are scoped to the page section they belong to (for example, the cart list), so a test never acts on the previous page while the next one is loading.

### Continuous integration

[GitHub Actions](.github/workflows/tests.yml) runs all automated tests on every push and pull request. If a test fails, a screenshot of the failure is saved as a downloadable artifact. The badge at the top of this page shows the latest result.

### Run the tests locally

```powershell
# 1. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1

# 2. Install Pytest and Playwright, then the Chromium browser
pip install -r automation/requirements.txt
python -m playwright install chromium

# 3. Run all tests
pytest automation -v

# Watch the browser while the tests run
pytest automation -v --headed --slowmo 500
```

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
| Test Accounts | `standard_user` (functional and automated regression testing), `problem_user` and `error_user` (bug finding) |
| Automation | Python, Playwright, Pytest, GitHub Actions (Ubuntu, Chromium) |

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
├── automation/
│   ├── requirements.txt    # Python packages for the automated tests
│   └── tests/
│       ├── conftest.py     # Fixtures: logged_in_page, checkout_page, overview_page
│       ├── test_login.py   # TC-LOGIN-001 to 006
│       ├── test_cart.py    # TC-CART-001 to 006
│       └── test_checkout.py # TC-CHECKOUT-001 to 006
└── .github/workflows/
    └── tests.yml           # GitHub Actions: runs the tests on every push
```

## Deliverables

| Deliverable | Status |
|---|---|
| [Test Plan](test-plan/Test_Plan.md) | ✅ Done |
| [Test Cases](test-cases/Test_Cases.md) | ✅ Done (26 cases) |
| Test Execution | ✅ Done for standard_user, problem_user, and error_user |
| Bug Reports | ✅ Done (11 bugs reported) |
| [Test Summary Report](test-execution/Test_Summary_Report.md) | ✅ Done |
| [Automated Tests](automation/tests/) | ✅ Done (18 tests) |
| [CI pipeline](.github/workflows/tests.yml) | ✅ Done (GitHub Actions) |

## Tools

- **Testing:** Google Chrome, manual testing
- **Documentation:** VS Code, Markdown
- **Bug evidence:** Jam.dev, Chrome DevTools
- **Version control:** Git, GitHub
- **Automation:** Python, Playwright, Pytest
- **CI:** GitHub Actions

## What I Learned

See [Lessons Learned](test-execution/Test_Summary_Report.md#9-lessons-learned) in the Test Summary Report.
