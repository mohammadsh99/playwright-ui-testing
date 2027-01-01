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

            page.locator("#firstName").fill("Jane")
            page.locator("#lastName").fill("Doe")
            page.locator("#userEmail").fill("jane.doe@example.com")
            page.locator("#userNumber").fill("1234567890")
            page.locator("label[for='gender-radio-1']").click()
            page.locator("label[for='hobbies-checkbox-1']").click()
            page.locator("label[for='hobbies-checkbox-2']").click()
            page.locator("#currentAddress").fill("123 Example Street")

            submit_button = page.get_by_role("button", name="Submit")
            expect(page.locator("#firstName")).to_have_value("Jane")
            expect(page.locator("#lastName")).to_have_value("Doe")
            expect(page.locator("#userEmail")).to_have_value("jane.doe@example.com")
            expect(page.locator("#userNumber")).to_have_value("1234567890")
            expect(page.locator("#currentAddress")).to_have_value("123 Example Street")
            expect(page.locator("#gender-radio-1")).to_be_checked()
            expect(page.locator("#hobbies-checkbox-1")).to_be_checked()
            expect(submit_button).to_be_visible()
            expect(submit_button).to_be_enabled()

            page.locator("#state").click()
            page.get_by_text("NCR", exact=True).click()
            page.locator("#city").click()
            page.get_by_text("Delhi", exact=True).click()
            expect(page.locator("#state")).to_contain_text("NCR")
            expect(page.locator("#city")).to_contain_text("Delhi")

            submit_button.click()
            expect(page.get_by_text("Thanks for submitting the form", exact=True)).to_be_visible()
            modal = page.locator(".modal-content")
            expect(modal).to_contain_text("Jane Doe")
            expect(modal).to_contain_text("jane.doe@example.com")
            expect(modal).to_contain_text("1234567890")
            expect(modal).to_contain_text("123 Example Street")
            expect(modal).to_contain_text("NCR Delhi")
            expect(modal).to_contain_text("Male")

            screenshots = Path(__file__).resolve().parent / "screenshots"
            screenshots.mkdir(exist_ok=True)
            page.screenshot(
                path=screenshots / "registration_result.png",
                animations="disabled",
            )
            print("Registration test passed")
        finally:
            context.close()
    finally:
        browser.close()
