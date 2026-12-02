from seleniumpagefactory import PageFactory
from selenium.webdriver.common.by import By

class ScheduleTest(PageFactory):
    def __init__(self , driver):
        self.driver = driver

    locators = {
        'scheduled_test_path' : (By.XPATH, '/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[7]/div[2]/a')
    }

    def schedule_test_mt(self):
        self.scheduled_test_path.click()

