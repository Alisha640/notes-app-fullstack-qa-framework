from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage

class ShadowDomPage(BasePage):
    SHADOW_HOST = (By.ID, "shadow-host")
    INNER_ELEMENT = (By.ID, "my-btn")

    def get_shadow_host(self):
        return self.wait_for_element(self.SHADOW_HOST)

    def get_shadow_root_access(self, host):
        return self.driver.execute_script("return arguments[0].shadowRoot", host)

    def get_inner_element(self, root):
        return root.find_element(*self.INNER_ELEMENT)

    def hover_inner_element(self, btn):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        actions = ActionChains(self.driver)
        actions.move_to_element(btn).perform()