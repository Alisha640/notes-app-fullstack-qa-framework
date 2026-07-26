from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class LoginPage(BasePage):
    FLASH_MSG = (By.CSS_SELECTOR, '[data-testid = "alert-message"]')
    # data-testid is valid custom HTML that developers don't use for frontend work (less chances of continous changes) so mostly prefered by QA teams- best locator to use if present
    EMAIL_FIELD = (By.CSS_SELECTOR, '[data-testid = "login-email"]')
    PASSWORD_FIELD = (By.CSS_SELECTOR, '[data-testid = "login-password"]')
    LOGIN_BTN = (By.CSS_SELECTOR, '[data-testid = "login-submit"]')

    def enter_credentials(self, email, password):
        self._close_ad_if_present()
        self.wait_for_element(self.EMAIL_FIELD).send_keys(email)
        self.wait_for_element(self.PASSWORD_FIELD).send_keys(password)

    def click_login(self):
        self._close_ad_if_present()
        self.safe_click(self.LOGIN_BTN)
    
    def get_flash_text(self):
        return self.wait_for_element(self.FLASH_MSG).text