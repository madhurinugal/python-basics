from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser =p.chromium.launch(headless= False)
    page=browser.new_page()
    page.goto("https://uncodemy.com/")
    cate=page.locator ('//button[@id="homeCategoriesBtn"]')
    ds=page.locator ('//button[text()="Data Science"]')
    fsd=page.locator('//button[text()="Full Stack Development"]')
    st=page.locator('//button[text()="Software Testing"]')
    dm=page.locator('//button[text()="Digital Marketing"]')
    jt=page.locator('//button[text()="Java Technology+"]')
    ns=page.locator('//button[text()="Network & Security"]')
    pl=page.locator('//button[text()="Programming Language"]')
    ct=page.locator('//button[text()="Cloud Tools"]')
    cadt=page.locator('//button[text()="CAD Training"]')
    gd=page.locator('//button[text()="Graphic Designing"]')

# # Data Science Menu
    ds1=page.locator('//a[@href="/course/data-science-machine-learning-using-python-training-course-in-noida"]')
    ds2=page.locator('//a[@href="/course/data-analytics-using-python-training-course-in-noida"]')
    ds3=page.locator('//a[@href="/course/machine-learning-using-python-training-course-in-noida"]')
    ds4=page.locator('//a[@href="/course/ai-using-python-training-course-in-noida"]')
    ds5=page.locator('(//a[@href="/course/business-analyst-training-course-in-noida"])[1]')
    ds6=page.locator('(//a[@href="/course/python-training-course-in-noida"])[1]')
    ds_list=[ds1,ds2,ds3,ds4,ds5,ds6]
    for i in ds_list:
        cate.hover()
        ds.hover()
        i.click()
        page.wait_for_load_state('load')
        page.go_back()

# # Full Stack Development Menu
    fsd1=page.locator('//a[@href="/course/full-stack-with-nodejs-training-course-in-noida"]')
    fsd2=page.locator('(//a[@href="/course/python-full-stack-training-course-in-noida"])[1]')
    fsd3=page.locator('//a[@href="/course/java-full-stack-using-react-training-course-in-noida"]')
    fsd4=page.locator('(//a[@href="/course/web-designing-training-course-in-noida"])[1]')
    fsd5=page.locator('(//a[@href="/course/angular-training-course-in-noida"])[1]')
    fsd6=page.locator('(//a[@href="/course/react-js-training-course-in-noida"])[1]')
    fsd7=page.locator('(//a[@href="/course/mean-stack-development-training-course-in-noida"])[1]')
    fsd8=page.locator('(//a[@href="/course/mern-stack-development-training-course-in-noida"])[1]')
    fsd_list=[fsd1,fsd2,fsd3,fsd4,fsd5,fsd6,fsd7,fsd8]
    for i in fsd_list:
        cate.hover()
        fsd.hover()
        i.click()
        page.wait_for_load_state('load')
        page.go_back()

# # Softeware Testing Menu
    st1=page.locator('(//a[@href="/course/software-testing-training-course-in-noida"])[1]')
    st2=page.locator('//a[@href="/course/automation-testing-course-in-noida"]')
    st3=page.locator('(//a[@href="/course/manual-testing-course-in-noida"])[1]')
    st4=page.locator('(//a[@href="/course/istqb-training-course-in-noida"])[1]')
    st5=page.locator('(//a[@href="/course/manual-selenium-training-course-in-noida"])[1]')
    st_list=[st1,st2,st3,st4,st5]
    for i in st_list:
        cate.hover()
        st.hover()
        i.click()
        page.wait_for_load_state('load')
        page.go_back()

# # Digital Marketing Menu
    dm1=page.locator('(//a[@href="/course/digital-marketing-training-course-in-noida"])[1]')
    dm2=page.locator('(//a[@href="/course/advance-digital-marketing-training-course-in-noida"])[1]')
    dm3=page.locator('(//a[@href="/course/seo-training-course-in-noida"])[1]')
    dm_list=[dm1,dm2,dm3]
    for i in dm_list:
        cate.hover()
        dm.hover()
        i.click()
        page.wait_for_load_state('load')
        page.go_back()

# Java Technology+ Menu
    jt1=page.locator('(//a[@href="/course/java-for-beginners-training-course-in-noida"])[1]')
    jt2=page.locator('(//a[@href="/course/java-expert-training-course-in-noida"])[1]')
    jt3=page.locator('(//a[@href="/course/spring-boot-microservices-security-with-hibernate-training-course-in-noida"])[1]')
    jt_list=[jt1,jt2,jt3]
    for i in jt_list:
        cate.hover()
        jt.hover()
        i.click()
        page.wait_for_load_state('load')
        page.go_back()
   
# Network & Security Menu
    ns1=page.locator('(//a[@href="/course/ethical-hacking-course-in-noida"])[1]')
    ns2=page.locator('(//a[@href="/course/ccnp-training-course-in-noida"])[1]')
    ns3=page.locator('(//a[@href="/course/mcsa-training-course-in-noida"])[1]')
    ns_list=[ns1,ns2,ns3]
    for i in ns_list:
        cate.hover()
        ns.hover()
        i.click()
        page.wait_for_load_state('load')
        page.go_back()


# Programming Language Menu
    pl1=page.locator('(//a[@href="/course/c-with-data-structure-and-algorithm-training-course-in-noida"])[1]')
    pl2=page.locator('(//a[@href="/course/cpptraining-training-course-in-noida"])[1]')
    pl3=page.locator('(//a[@href="/course/net-4-months-training-course-in-noida"])[1]')
    pl4=page.locator('(//a[@href="/course/dotnet-full-stack-training-course-in-noida"])[1]')
    pl_list=[pl1,pl2,pl3,pl4]
    for i in pl_list:
        cate.hover()
        pl.hover()
        i.click()
        page.wait_for_load_state('load')
        page.go_back()

# Cloud Tools Menu
    ct1=page.locator('(//a[@href="/course/cloud-computing-training-course-in-noida"])[1]')
    ct2=page.locator('(//a[@href="/course/aws-training-course-in-noida"])[1]')
    ct3=page.locator('(//a[@href="/course/microsoft-azure-training-course-in-noida"])[1]')
    ct4=page.locator('(//a[@href="/course/salesforce-training-course-in-noida"])[1]')
    ct_list=[ct1,ct2,ct3,ct4]
    for i in ct_list:
        cate.hover()
        ct.hover()
        i.click()
        page.wait_for_load_state('load')
        page.go_back()
        
# CAD Training Menu
    cadt1=page.locator('(//a[@href="/course/autocad-training-course-in-noida"])[1]')
    cadt2=page.locator('(//a[@href="/course/cnc-programming-training-course-in-noida"])[1]')
    cadt_list=[cadt1,cadt2]
    for i in cadt_list:
        cate.hover()
        cadt.hover()
        i.click()
        page.wait_for_load_state('load')
        page.go_back()


# Graphic Designing Menu
    cate=page.locator ('//button[@id="homeCategoriesBtn"]').hover()
    page.wait_for_timeout(500)
    gd=page.locator('//button[text()="Graphic Designing"]').hover()
    page.wait_for_timeout(500)
    gd1=page.locator('(//a[@href="/course/graphic-designing-training-course-in-noida"])[1]').click()
    page.wait_for_timeout(500)
    page.wait_for_load_state('load')
    page.go_back()
    




    


  

   

