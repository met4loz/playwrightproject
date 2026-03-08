import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://practice.expandtesting.com/inputs")
    page.get_by_role("spinbutton", name="Input: Number").click()
    page.get_by_role("spinbutton", name="Input: Number").click()
    page.get_by_role("spinbutton", name="Input: Number").fill("100")
    page.get_by_role("spinbutton", name="Input: Number").press("Tab")
    page.get_by_role("textbox", name="Input: Text").press("CapsLock")
    page.get_by_role("textbox", name="Input: Text").fill("TEXT")
    page.get_by_role("textbox", name="Input: Password").fill("P")
    page.get_by_role("textbox", name="Input: Password").press("CapsLock")
    page.get_by_role("textbox", name="Input: Password").fill("Password")
    page.get_by_role("textbox", name="Input: Date").fill("1991-01-01")
    page.get_by_role("button", name="Display Inputs").click()
    print("done")
    test

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
