from seleniumpagefactory.Pagefactory import PageFactory
from selenium.webdriver.common.by import By

class SoftwareInstallation(PageFactory):
    def __init__(self, driver):
        self.driver = driver

    locators = {
        'software_installation_path' : (By.XPATH , '/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[5]/div[2]/a/span[2]')
    }

    def software_installation_mt(self):
        self.software_installation_path.click()

