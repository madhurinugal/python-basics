from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Alerts.html")
    # Alert with Ok
    page.once("dialog", lambda dialog: dialog.accept())
    page.locator('//button[@onclick="alertbox()"]').click()
    page.wait_for_timeout(2000)

    # Alert with Okay and Cancel
    page.locator('//a[@href="#CancelTab"]').click()
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.locator('//button[@onclick="confirmbox()"]').click()
    page.wait_for_timeout(2000)

    #Alert with Text Box
    page.locator('//a[@href="#Textbox"]').click()
    page.once("dialog", lambda dialog: dialog.accept("Madhuri"))
    page.locator('//button[@onclick="promptbox()"]').click()

    page.wait_for_timeout(5000)

# accept() - to click on ok
# dismiss() - to click on cancel
# accept("Madhuri") - type any message into the alert
