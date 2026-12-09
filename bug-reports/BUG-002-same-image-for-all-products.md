# BUG-002: All products display the same image

| Field | Value |
|---|---|
| **Bug ID** | BUG-002 |
| **Related Test Case** | TC-PRODUCT-001 |
| **Environment** | Windows, Google Chrome, https://www.saucedemo.com/ |
| **Test Account** | problem_user |
| **Severity** | Medium |
| **Priority** | Medium |
| **Reproducible** | Always |
| **Status** | Open |

## Steps to Reproduce
1. Log in as problem_user / secret_sauce.
2. Look at the product images on the Products page.

## Expected Result
Each product displays its own image that matches its name and description.

## Actual Result
Every product displays the same image of a dog instead of its own product image.

## Impact
Customers cannot see what they are buying. The same login with standard_user shows the correct images.

## Evidence
- Screenshot: [BUG-002.png](../screenshots/BUG-002.png)
- Jam recording: https://jam.dev/c/2ed9137d-d634-4b74-bcf8-1e952664e4b9
