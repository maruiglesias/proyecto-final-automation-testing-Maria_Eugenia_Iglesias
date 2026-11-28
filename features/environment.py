from selenium import webdriver

def before_scenario(context,scenario):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--incognito")
    context.driver = webdriver.Chrome(options=options)

def after_scenario (context,scenario):
    context.driver.quit()
