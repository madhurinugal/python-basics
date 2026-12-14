from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")

    # Basic Info
    page.locator ('//input[@placeholder="First Name"]').fill('Madhu')
    page.locator ('//input[@placeholder="Last Name"]').fill('Nugal')
    page.locator('//textarea[contains(@class,"form-control")]').fill('zingidimol,Ponda,Goa')
    page.locator('//input[@type="email"]').fill('madhuri.nugal@gmail.com')
    page.locator('//input[@type="tel"]').fill('9527769373')
    page.wait_for_timeout(2000)

    # Radio and Checkbox
    page.locator('//input[@type="radio" and @value="FeMale"]').check()
    page.locator('//input[@id="checkbox1" and @value="Cricket"]').check()
    page.locator('//input[@id="checkbox2" and @value="Movies"]').check()
    page.wait_for_timeout(2000)

    # Languages ( Multi select Dropdown)
    page.locator('//div[@id="msdd"]').click()
    l1=page.locator('//a[text()="Arabic"]')
    l2=page.locator('//a[text()="Croatian"]')
    l3=page.locator('//a[text()="Finnish"]')
    l4=page.locator('//a[text()="Polish"]')
    l5=page.locator('//a[text()="Japanese"]')
    list=[l1,l2,l3,l4,l5]
    for i in list:
        i.click()
    page.locator('//label[text()="Languages"]').click() #need to click some where to close the dropdown
    page.wait_for_timeout(2000)

    page.locator('//select[@id="Skills"]').select_option("Art Design")
    # Type and Enter Dropdown
    page.locator('//span[@role="combobox"]').click()
    page.locator('//input[@role="textbox"]').type("Japan")
    page.locator('//input[@role="textbox"]').press("Enter")

    # Select Dropdown
    page.locator('//select[@id="yearbox"]').select_option("1985")
    page.locator('//select[@placeholder="Month"]').select_option("December")
    page.locator('//select[@id="daybox"]').select_option("4")

    # Choose Files
    page.set_input_files('//input[@id="imagesrc"]',"D://Playwright//screenshots//login1.png")
    page.wait_for_timeout(5000)