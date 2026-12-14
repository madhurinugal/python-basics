from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.demoblaze.com/")
    page.wait_for_timeout(2000)

    # Login Process
    page.locator('//a[@id="login2"]').click()
    page.locator('//input[@id="loginusername"]').fill("madhuri.nugal@gmail.com")
    page.locator('//input[@id="loginpassword"]').fill("play123")
    page.locator('//button[@onclick="logIn()"]').click()
    page.wait_for_timeout(2000)

    # Select Products
    page.locator('(//a[@class="list-group-item"])[2]').click()
    page.wait_for_timeout(2000)
    page.locator('//a[text()="HTC One M9"]').click()
    page.wait_for_timeout(5000)
    page.once("dialog", lambda dialog: dialog.accept())
    page.locator('//a[@onclick="addToCart(7)"]').click()
    page.wait_for_timeout(2000)

    # Clicking on Cart
    page.locator('//a[@id="cartur"]').click()
    page.locator('//button[@type="button" and text()="Place Order"]').click()
    
    # Filling Details
    page.locator('//input[@id="name"]').fill("madhuri")
    page.locator('//input[@id="country"]').fill("India")
    page.locator('//input[@id="city"]').fill("Ponda")
    page.locator('//input[@id="card"]').fill("1234567")
    page.wait_for_timeout(2000)
    page.locator('//input[@id="month"]').fill("4")
    page.locator('//input[@id="year"]').fill("1985")
    page.wait_for_timeout(2000)
    page.locator('//button[text()="Purchase"]').click()
    page.wait_for_timeout(2000)
   
    # page.locator('(//a[@class="list-group-item"])[3]').click()
    # page.wait_for_timeout(2000)
    # page.locator('(//a[@href="prod.html?idp_=11"])[2]').click()
    # page.wait_for_timeout(2000)


    # # page.locator('//a[text()="Monitors"]').click()
    # # page.wait_for_timeout(3000)
    
    # # product = page.locator('//a[text()="Apple monitor 24"]')
    # # product.wait_for(state="visible")
    # # product.click()
    # # page.wait_for_timeout(2000)
    # # page.once("dialog", lambda dialog: dialog.accept())
    # # page.locator('//a[@onclick="addToCart(10)"]').click()  
   
    # # page.wait_for_timeout(2000)
    # # page.locator('//a[@href="prod.html?idp_=14"]').click()
    # # page.once("dialog", lambda dialog: dialog.accept())
    # # page.locator('//a[@onclick="addToCart(14)"]').click()  

   
   