import sys
import os
import time
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
import allure
from pages.shadow_dom_page import ShadowDomPage
from config import SHADOW_DOM_PAGE

@pytest.mark.regression
@allure.title("Validation of Shadow DOM Element Access and Interaction")
@allure.severity(allure.severity_level.MINOR)
def test_shadow_element_access(driver):
    driver.get(SHADOW_DOM_PAGE)
    shadow_dom_page = ShadowDomPage(driver)
    shadow_host = shadow_dom_page.get_shadow_host()
    shadow_root = shadow_dom_page.get_shadow_root_access(shadow_host)
    inner_button = shadow_dom_page.get_inner_element(shadow_root)
    default_color = inner_button.value_of_css_property("background-color")
    shadow_dom_page.hover_inner_element(inner_button)
    time.sleep(0.8)  #waited few secs for color transition to end so that color assertion doesn't mismatch/fail as selenium fetches too fast
    hover_color = inner_button.value_of_css_property("background-color")
    assert hover_color != default_color
    inner_button.click()