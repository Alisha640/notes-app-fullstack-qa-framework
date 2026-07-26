from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException, ElementClickInterceptedException

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)
        self.short_wait = WebDriverWait(driver, 5)

    def retry_on_stale(self, action, attempts=3):
        """
        Retries an action if it hits a StaleElementReferenceException.
        'action' must be a function with no arguments (use a lambda to wrap your call).
        """
        last_exception = None
        for _ in range(attempts):
            try:
                return action()
            except StaleElementReferenceException as e:
                last_exception = e
                continue
        raise last_exception

    def _close_ad_if_present(self):
        try:
            self.driver.switch_to.frame("aswift_1")
            self.driver.switch_to.frame("ad_iframe")
            close_btn = self.wait.until(EC.element_to_be_clickable((By.ID, "dismiss-button")))
            close_btn.click()
        except:
            pass 
        finally:
            self.driver.switch_to.default_content()

    # adding this method becoz after saving a new note everytime the page reloads 
    def wait_for_page_reload(self, old_element):
        self.wait.until(EC.staleness_of(old_element))
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        # document.readyState is a built-in browser property that reports the new page's loading progress as sometimes the page is half build nd elements r still rendering

    def wait_for_value(self, locator, expected_value):
        def check():
            return self.wait.until(lambda d: self.driver.find_element(*locator).get_attribute("value") == expected_value)
        self.retry_on_stale(check)

    def wait_for_element(self, locator):
        # element exists in DOM AND is visible
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        # element exists and is interactable
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_for_all(self, locator):
        # multiple same elements — returns list
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def wait_for_presence(self, locator):
        # element exists in DOM but may be hidden
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_for_url_contains(self, text):
        return self.wait.until(EC.url_contains(text)) #EC.url_contains() returns bool

    def wait_for_given_text_in_element(self, locator, giventext):
        self.wait.until(EC.text_to_be_present_in_element(locator, giventext))
        return self.driver.find_element(*locator).text

    def wait_for_alert(self):
        # JS alerts return an object — use .accept(), .dismiss(), .send_keys()
        return self.wait.until(EC.alert_is_present())

    def is_element_visible(self, locator):
        # returns True/False — use for optional elements
        try:
            self.short_wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False

    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def safe_click(self, locator):
        def do_click():
            element = self.wait_for_clickable(locator)
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
            try:
                element.click()
            except ElementClickInterceptedException:
                self.driver.execute_script("arguments[0].click();", element)
        self.retry_on_stale(do_click)

    def take_screenshot(self):
        return self.driver.get_screenshot_as_png()