from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from Pages.base_page import BasePage


class CheckoutComplete(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    BACK_HOME_BUTTON = (By.ID, "back-to-products")
    GENERATE_PDF_ORDER = (By.ID, "generate-pdf-order")


    def click_back_home(self):
        self.wait.until(EC.visibility_of_element_located(self.BACK_HOME_BUTTON)).click()
        return self

    def click_generate_pdf_order(self):
        self.wait.until(EC.visibility_of_element_located(self.GENERATE_PDF_ORDER)).click()
        return self