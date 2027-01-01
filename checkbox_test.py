from playwright.sync_api import expect, sync_playwright


with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    try:
        context = browser.new_context()
        try:
            page = context.new_page()
            page.goto(
                "https://the-internet.herokuapp.com/checkboxes",
                wait_until="domcontentloaded",
                timeout=60000,
            )
            checkbox1 = page.locator("input[type='checkbox']").nth(0)
            checkbox2 = page.locator("input[type='checkbox']").nth(1)
            checkbox1.check()
            checkbox2.uncheck()

            expect(checkbox1).to_be_visible()
            expect(checkbox2).to_be_visible()
            expect(checkbox1).to_be_checked()
            expect(checkbox2).not_to_be_checked()
            print("Checkbox test passed")
        finally:
            context.close()
    finally:
        browser.close()
