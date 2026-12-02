from selenium.webdriver.common.by import By
from seleniumpagefactory.Pagefactory import PageFactory


class UploadTestPapers(PageFactory):
    def __init__(self,driver):
        self.driver = driver

    locators = {
        'upload_test_papers_path' : (By.XPATH , '/html/body/form/div[3]/div[1]/div/div[1]/div[1]/div/div/div/div/div[6]/div[3]/a')
    }

    def upload_test_papers_mt(self):
        self.upload_test_papers_path.click()
#
