from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)

    def navegar_a_checkout(self):
        self.driver.find_element(By.ID,"checkout").click()
                   
    def ingresar_nombre(self, nombre):
        self.wait.until(EC.presence_of_element_located((By.ID,"first-name"))).send_keys(nombre)

    def ingresar_apellido(self, apellido):
        self.driver.find_element(By.ID,"last-name").send_keys(apellido)

    def ingresar_zip_code(self, zipCode):
        self.driver.find_element(By.ID,"postal-code").send_keys(zipCode)      

    def hacer_click_continue(self):
        self.driver.find_element(By.ID,"continue").click()

    def hacer_click_finish(self):
        self.driver.find_element(By.ID,"finish").click()     

    def mensaje_checkout(self):
        mensaje_checkout = self.driver.find_element(By.XPATH,"//h2[@class='complete-header']")
        return mensaje_checkout.text
