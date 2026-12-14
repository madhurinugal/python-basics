from playwright.sync_api import sync_playwright
with sync_playwright() as p:

    # browser = p.chromium.launch(headless= False)
    # page=browser.new_page()
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.tranktechnologies.com/")

#     # Verticals - Trading Menu
    # verticals = page.locator('(//a[text()="Verticals"])[1]')
#     trading = page.locator('//strong[text()="Trading"]')
#     T1=page.locator('(//a[text()="Stock Trading"])[1]')
#     T2=page.locator('//a[text()="Algo Trading"]')
#     T3=page.locator('//a[text()="Paper Trading"]')
#     T4=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
#     T5=page.locator('(//a[text()="CFD Trading"])[1]')
#     T6=page.locator('(//a[text()="Web Portal Trading"])[1]')
#     T7=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
#     T = [T1,T2,T3,T4,T5,T6,T7]
#     for i in T:
#         verticals.hover()
#         trading.hover()
#         i.click()
#         page.wait_for_load_state('load')
#         page.go_back()
#         page.wait_for_timeout(1000)

#      # Verticals - Retail and Ecommerce 
#     recom=page.locator('//strong[text()="Retail and Ecommerce"]')
#     re1=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[1]') #not working
#     re2=page.locator('//a[text()="eCommerce App Development"]')
#     re = [re1,re2]
#     for i in re:
#         verticals.hover()
#         recom.hover()
#         i.click()
#         page.wait_for_load_state('load')
#         page.go_back()
#         page.wait_for_timeout(1000)

#      # Verticals - Healthcare 
#     healthcare = page.locator('//strong[text()="Healthcare"]')
#     h1 = page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
#     h2 = page.locator('(//a[text()="Health tracking App"])[1]')
#     h = [h1,h2]
#     for i in h:
#         verticals.hover()
#         healthcare.hover()
#         i.click()
#         page.wait_for_load_state('load')
#         page.go_back()
#         page.wait_for_timeout(1000)

#     # Verticals - Fintech 
#     fintech = page.locator('//strong[text()="Fintech"]')
#     f1=page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
#     f2=page.locator('(//a[text()="Crypto"])[1]')
#     f = [f1,f2]
#     for i in f:
#         verticals.hover()
#         fintech.hover()
#         i.click()
#         page.wait_for_load_state('load')
#         page.go_back()
#         page.wait_for_timeout(1000)

       # Verticals - Custom App
    # customapp = page.locator('//strong[text()="Custom App"]') 
    # ca1 = page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]') 
    # ca2 = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-crm-development-company"])[1]') 
    # ca3 = page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]') 
    # ca4 = page.locator('(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]') 
    # ca5 = page.locator('(//a[@href="https://www.tranktechnologies.com/travel-mobile-app-development-company"])[1]') 
    # ca6 = page.locator('(//a[@href="https://www.tranktechnologies.com/e-learning-mobile-app-development-company"])[1]') 
    # ca7 = page.locator('(//a[text()="Dating App Development"])[1]') 
    # ca8 = page.locator('(//a[text()="Real Estate"])[1]') 
    # ca9 = page.locator('(//a[text()="CRM Development USA"])[1]') 
    # ca=[ca1,ca2,ca3,ca4,ca5,ca6,ca7,ca8,ca9]
    # for i in ca:
    #     verticals.hover()
    #     customapp.hover()
    #     i.click()
    #     page.wait_for_load_state('load')
    #     page.go_back()
    #     page.wait_for_timeout(1000)
   

    

#     # Technologies - eCommerce Development
#     technologies = page.locator('(//a[text()="Technologies"])[1]')
#     tech = page.locator('//strong[text()="eCommerce Development"]')
#     th1 = page.locator('//a[text()="Magento Development"]')
#     th2 = page.locator('(//a[text()="Opencart Development"])[1]')
#     th3 = page.locator('(//a[text()="Codeigniter Development"])[1]')
#     th4 = page.locator('(//a[text()="WordPress Development"])[1]')
#     th5 = page.locator('(//a[text()="Big Commerce"])[1]')
#     th6 = page.locator('(//a[text()="Shopify Development"])[1]')
#     th7 = page.locator('(//a[text()="CS-Cart Development"])[1]')
#     th8 = page.locator('(//a[text()="Node JS Development"])[1]')
#     th9 = page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
#     th10 = page.locator('(//a[text()="Woo Commerce"])[1]')
#     th11 = page.locator('(//a[text()="Laravel Development"])[1]')
#     th12 = page.locator('(//a[text()="Prestashop Development"])[1]')
#     th13 = page.locator('(//a[text()="Drupal Development"])[1]')
#     th14 = page.locator('(//a[text()="Wix Development"])[1]')
#     th15 = page.locator('(//a[text()="Joomla Development"])[1]')
#     th16 = page.locator('(//a[text()="React JS Development"])[1]')
#     th17 = page.locator('(//a[text()="Express JS Development"])[1]')
#     th = (th1, th2, th3, th4, th5, th6, th7, th8, th9, th10, th11, th12, th13, th14, th15, th16, th17)
#     for i in th:
#         technologies.hover()
#         tech.hover()
#         i.click()
#         page.wait_for_load_state('load')
#         page.go_back()
#         page.wait_for_timeout(1000)

#     # Technologies - Mobile App Development
#     mad = page.locator('//strong[text()="Mobile App Development"]')
#     md1=page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
#     md2=page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
#     md3=page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
#     md4=page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
#     md5=page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
#     md6=page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
#     md7=page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
#     md8=page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')
#     md=[md1,md2,md3,md4,md5,md6,md7,md8]
#     for i in md:
#         technologies.hover()
#         mad.hover()
#         i.click()
#         page.wait_for_load_state('load')
#         page.go_back()
#         page.wait_for_timeout(1000)

#  # Technologies - Artificial Intelligence
#     technologies = page.locator('(//a[text()="Technologies"])[1]').hover()
#     ai = page.locator('//strong[text()="Artificial Intelligence"]').click()
#     page.wait_for_timeout(2000)

    # # Blog - Categories
    # page.locator('(//a[text()="Blog"])[1]').click() 
    # c1=page.locator('(//a[text()="App Development"])[3]')
    # c2=page.locator('(//a[text()="Artificial Intelligence"])[3]')
    # c3=page.locator('//a[text()="Content Marketing"]')
    # c4=page.locator('(//a[text()="CRM Development"])[3]')
    # c5=page.locator('(//a[text()="Digital Marketing"])[2]')
    # c6=page.locator('(//a[text()="ECommerce Development"])[5]')
    # c7=page.locator('(//a[text()="Email Marketing"])[2]')
    # c8=page.locator('(//a[text()="Graphic Design"])[3]')
    # c9=page.locator('//a[text()="Software & IT Company"]')
    # c10=page.locator('(//a[text()="Software Development"])[2]')
    # c11=page.locator('(//a[text()="UI UX Design"])[6]')
    # c12=page.locator('(//a[text()="Web Development"])[6]')
    # c =[c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12]
    # for i in c:
    #     i.click()
    #     page.wait_for_load_state('load')
    #     page.go_back()
    #     page.wait_for_timeout(1000)

    # Language
    # page.locator('//select[@id="countrySelector"]').select_option("India")
    # page.wait_for_timeout(2000)
    # page.locator('//select[@id="countrySelector"]').select_option("USA")
    # page.wait_for_timeout(2000)
    # page.locator('//select[@id="countrySelector"]').select_option("UAE")
    # page.wait_for_timeout(2000)

    # # Portifolio
    # portfolio=page.locator('//a[text()="Portfolio"]')
    # p1=page.locator('//a[@href="https://www.icshomework.in/"]')
    # p2=page.locator('//a[@href="https://www.wingspharma.com/"]')
    # p3=page.locator('//a[@href="https://arenasonipat.com/"]')
    # p4=page.locator('//a[@href="https://home360stores.com/"]')
    # p5=page.locator('(//a[text()="View More"])[5]')
    # p6=page.locator('//a[@href="https://cordscable.tranktechnologies.com/"]')
    # p=[p1,p2,p3,p4,p5,p6]
    # for i in p:
    #     portfolio.click()
    #     i.click()
    #     page.wait_for_load_state('load')
    #     page.go_back()
    #     page.wait_for_timeout(1000)

    # # Contact Us Form
    # page.locator('(//a[text()="Contact us"])[1]').click()
    # page.locator('(//input[@placeholder="Your Name"])[2]').fill("madhuri")
    # page.locator('(//input[@placeholder="Your Mail"])[2]').fill("madhuri.nugal@gmail.com")
    # page.locator('(//input[@placeholder="Your Company"])[2]').type("webware")
    # page.locator('(//select[@name="service"])[2]').select_option("App Development")
    # page.locator('(//input[@placeholder="Your Phone"])[2]').fill("9527769373")
    # page.locator('(//textarea[@placeholder="Message"])[2]').type("This is a test message.")
    # page.wait_for_timeout(5000)
    # page.pause()

    # #Footer
    # #Footer - Web Development
    # w1=page.locator('//a[text()="Web Development"]')
    # w2=page.locator('//a[@href="https://www.tranktechnologies.com/cms-website-development-company"]')
    # w3=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[7]')
    # sw3=page.locator('//a[text()="Website Development"]')
    # w4=page.locator('//a[@href="https://www.tranktechnologies.com/custom-web-portal-development-company"]')
    # w=[w1,w2,w3,w4]
    # for i in w:
    #     i.click()
    #     page.wait_for_load_state("load")
    #     page.go_back()
    #     page.wait_for_timeout(5000)
    #     if i == w3:
    #         i.click()       # Click eCommerce Development to open the submenu
    #         sw3.click()    # Click Website Development
    #         page.wait_for_load_state("load")
    #         page.go_back()
    #         page.wait_for_timeout(1000)
        

    # #Footer - UI UX Design
    # page.locator('//a[text()="UI UX Design"]')
    # page.locator('//a[@href="https://www.tranktechnologies.com/mobile-app-design-company"]')
    # page.locator('//a[@href="https://www.tranktechnologies.com/responsive-web-design-company"]')
    # page.locator('//a[@href="https://www.tranktechnologies.com/brand-identity-design-services-company"]')

    # #Footer - App Development
    # page.locator('//a[text()="App Development"]')
    # page.locator('//a[@href="https://www.tranktechnologies.com/ios-mobile-app-development-company"]')
    # page.locator('//a[@href="https://www.tranktechnologies.com/android-mobile-app-development-company"]')
    # page.locator('(//a[text()="Android App Development"])[2]')
    # page.locator('(//a[text()="App Development"])[2]')
    # page.locator('//a[@href="https://www.tranktechnologies.com/hybrid-mobile-app-development-company"]')
    # page.locator('(//a[@href="https://www.tranktechnologies.com/cross-platform-mobile-app-development-company"])[2]')
    # page.locator('//a[@href="https://www.tranktechnologies.com/progressive-web-app-development-company"]')

    # #Footer - Graphic Design
    # gd=page.locator('//a[@href="https://www.tranktechnologies.com/graphic-design-company"]')
    # gd1=page.locator('//a[@href="https://www.tranktechnologies.com/logo-design-company"]')
    # gd2=page.locator('//a[@href="https://www.tranktechnologies.com/banner-design-company"]')
    # gd3=page.locator('//a[@href="https://www.tranktechnologies.com/packaging-design-company"]')
    # gd4=page.locator('//a[@href="https://www.tranktechnologies.com/business-cards-design-company"]')
    # gd_list=[gd,gd1,gd2,gd3,gd4]
    # for i in gd_list:
    #     i.click()
    #     page.wait_for_load_state('load')
    #     page.go_back()
    #     page.wait_for_timeout(2000)

    #Footer - Social Media
    fb=page.locator('//a[@href="https://www.facebook.com/TrankTechnologies"]')
    linked=page.locator('//a[@href="https://in.linkedin.com/company/trank-technologies-official"]')
    insta=page.locator('//a[@href="https://www.instagram.com/tranktechnologies/"]')
    pin=page.locator('//a[@href="https://in.pinterest.com/tranktechnologies12/"]')
    twit=page.locator('//a[@href="https://twitter.com/tranktechno"]')
    yt=page.locator('//a[@href="https://www.youtube.com/channel/UCWu1Y-tfrXf-Utpaft830Cg"]')
    quora=page.locator('//a[@href="https://www.quora.com/profile/Trank-Technologies-1"]')
    social= [fb,linked,insta,pin,twit,yt,quora]
    for i in social:
        with context.expect_page() as new_page_info:
            i.click()
        new_tab = new_page_info.value
        new_tab.wait_for_load_state()
        new_tab.close()
        page.go_back()
        # page.wait_for_load_state('load')
        # 
        
    browser.close()

   

    # page.wait_for_timeout(5000)
    



    









       







        


    
    

    
   