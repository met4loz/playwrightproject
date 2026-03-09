import re
from selectors import SelectSelector

from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://practice.expandtesting.com/inputs")

    # Fill inputs
    page.get_by_role("spinbutton", name="Input: Number").fill("100")
    page.get_by_role("textbox", name="Input: Text").fill("TEXT")
    page.get_by_role("textbox", name="Input: Password").fill("Password")
    page.get_by_role("textbox", name="Input: Date").fill("1991-01-01")

    # Submit
    page.get_by_role("button", name="Display Inputs").click()

    # Assertions
    expect(page.locator("#output-number")).to_have_text("100")
    expect(page.locator("#output-text")).to_have_text("TEXT")
    expect(page.locator("#output-password")).to_have_text("Password")
    expect(page.locator("#output-date")).to_have_text("1991-01-01")

    print("Test passed, all values displayed correctly.")

    # ---------------------
    context.close()
    browser.close()

    """
    We can make more human readable assertions with the following code:

    def assert_value(page, locator, expected):
        actual = page.locator(locator).text_content().strip()

        if actual != expected:
            raise AssertionError(
                f"Test failed because value is not matching. Expected: {expected}, Actual: {actual}"
            )

        print(f"Assertion passed for {locator}. Value: {actual}")

        # Custom Assertions
        assert_value(page, "#output-number", "100")
        assert_value(page, "#output-text", "TEXT")
        assert_value(page, "#output-password", "Password")
        assert_value(page, "#output-date", "1991-01-01")
    """


with sync_playwright() as playwright:
    run(playwright)
