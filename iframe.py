from playwright.sync_api import sync_playwright
with sync_playwright() as p: 
    browser = p.chromium.launch(headless=False)
    context=browser.new_context()
    page=browser.new_page()
    page.goto("https://www.globalsqa.com/demo-site/draganddrop/#google_vignette")
    page.pause()

