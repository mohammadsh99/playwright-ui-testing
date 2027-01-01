from pathlib import Path

from playwright.sync_api import expect, sync_playwright


with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    try:
        context = browser.new_context()
        try:
            page = context.new_page()
            page.goto(
                "https://demoqa.com/automation-practice-form",
                wait_until="domcontentloaded",
                timeout=60000,
            )

            page.locator("#lastName").fill("Doe")
            page.locator("#userEmail").fill("jane.doe@example.com")
            page.locator("#userNumber").fill("1234567890")
            page.locator("label[for='gender-radio-1']").click()
            page.locator("label[for='hobbies-checkbox-1']").click()
            page.locator("label[for='hobbies-checkbox-2']").click()
            page.locator("#currentAddress").fill("123 Example Street")
            page.locator("#state").click()
            page.get_by_text("NCR", exact=True).click()
            page.locator("#city").click()
            page.get_by_text("Delhi", exact=True).click()

            page.get_by_role("button", name="Submit").click()
            expect(page.locator("#firstName")).to_have_value("")
            expect(page.locator("#firstName:invalid")).to_be_visible()
            expect(
                page.get_by_text("Thanks for submitting the form", exact=True)
            ).not_to_be_visible()

            screenshots = Path(__file__).resolve().parent / "screenshots"
            screenshots.mkdir(exist_ok=True)
            page.locator("#firstName").scroll_into_view_if_needed()
            page.screenshot(
                path=screenshots / "negative_result.png",
                animations="disabled",
            )
            print("Negative test passed")
        finally:
            context.close()
    finally:
        browser.close()
