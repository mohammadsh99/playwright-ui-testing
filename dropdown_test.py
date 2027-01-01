from playwright.sync_api import expect, sync_playwright


with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    try:
        context = browser.new_context()
        try:
            page = context.new_page()
            page.goto(
                "https://the-internet.herokuapp.com/dropdown",
                wait_until="domcontentloaded",
                timeout=60000,
            )
            dropdown = page.locator("#dropdown")
            dropdown.select_option(value="1")
            expect(dropdown).to_have_value("1")
            dropdown.select_option(label="Option 2")
            expect(dropdown).to_have_value("2")
            dropdown.select_option(index=1)
            expect(dropdown).to_have_value("1")
            print("Dropdown test passed")
        finally:
            context.close()
    finally:
        browser.close()
