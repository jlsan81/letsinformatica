from playwright.sync_api import sync_playwright

def verify_changes():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load the index file directly
        # Since I'm in the root, I can use absolute path
        import os
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/index.html")

        # Take a screenshot of the whole page
        page.screenshot(path="verification/index_full.png", full_page=True)

        # Check if the "Em breve!" buttons are disabled
        # There are two buttons with "Em breve!" text
        buttons = page.get_by_text("Em breve!")
        count = buttons.count()
        print(f"Found {count} 'Em breve!' buttons")

        for i in range(count):
            btn = buttons.nth(i)
            is_disabled = btn.is_disabled()
            print(f"Button {i+1} disabled: {is_disabled}")
            if not is_disabled:
                print(f"Error: Button {i+1} is not disabled")

            # Check semantics - ensure it's a button, not an anchor
            tag_name = btn.evaluate("el => el.tagName")
            print(f"Button {i+1} tag: {tag_name}")
            if tag_name != "BUTTON":
                print(f"Error: Button {i+1} is not a <button> tag")

        # Take a screenshot of one of the cards specifically
        # targeting the second card which has "Montagem de Computador"
        card = page.locator(".card").nth(1)
        card.screenshot(path="verification/card_screenshot.png")

        browser.close()

if __name__ == "__main__":
    verify_changes()
