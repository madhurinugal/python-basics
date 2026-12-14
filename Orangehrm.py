from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.locator ('//input[@name="username"]').fill('Admin')
    page.locator('//input[@name="password"]').type('admin123')
    page.locator('//button[@type="submit"]').click()
    page.locator('//span[text()="Buzz"]').click()
    page.locator('//textarea[@class="oxd-buzz-post-input"]').fill("Madhuri")
    page.wait_for_timeout(2000)
    page.locator('//button[@type="submit"]').click()
    page.wait_for_timeout(2000)
    page.pause()
    
   
    page.wait_for_timeout(5000)










    # id
    # role
    # placeholder, text
    # xpath any
    # class