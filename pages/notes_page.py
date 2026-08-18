from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class NotesPage(BasePage):
    CREATE_NOTE_BTN = (By.CSS_SELECTOR, '[data-testid="add-new-note"]')
    FORM_MODAL = (By.CSS_SELECTOR, "div.modal-body")
    CREATE_NOTE_FORM_CATEGORY = (By.CSS_SELECTOR, '[data-testid="note-category"]')
    CREATE_NOTE_FORM_TITLE = (By.CSS_SELECTOR, '[data-testid="note-title"]')
    CREATE_NOTE_FORM_DESCRIPTION = (By.CSS_SELECTOR, '[data-testid="note-description"]')
    CREATE_NOTE_FORM_CREATE_BTN = (By.CSS_SELECTOR, '[data-testid="note-submit"]')
    CREATE_NOTE_FORM_MODAL = (By.CLASS_NAME, "modal-dialog")
    MODAL_BACKDROP = (By.CSS_SELECTOR, "div.modal.modal-background.fade.show.bg-black.bg-opacity-75")
    NOTES_LIST = (By.CSS_SELECTOR, '[data-testid="note-card"]')
    NOTE_CARD_TITLE = (By.CSS_SELECTOR, '[data-testid="note-card-title"]')
    MARK_COMPLETE = (By.CSS_SELECTOR, '[data-testid="toggle-note-switch"]')
    DELETE_NOTE_BTN = (By.CSS_SELECTOR, '[data-testid="note-delete"]')
    DELETE_MODAL = (By.CSS_SELECTOR, '[data-testid="note-delete-dialog"]')
    DELETE_CONFIRM_BTN = (By.CSS_SELECTOR, '[data-testid="note-delete-confirm"]')
    SEARCH_FIELD = (By.CSS_SELECTOR, '[data-testid="search-input"]')
    SEARCH_BTN = (By.CSS_SELECTOR, '[data-testid="search-btn"]')

    def click_add_note_btn(self):
        self.safe_click(self.CREATE_NOTE_BTN)
        self.wait_for_clickable(self.CREATE_NOTE_FORM_TITLE)

    def select_note_form_category(self, text):
        select = Select(self.wait_for_element(self.CREATE_NOTE_FORM_CATEGORY))
        select.select_by_visible_text(text)

    def enter_note_form_title(self, title):
        def do_enter():
            field = self.wait_for_clickable(self.CREATE_NOTE_FORM_TITLE)
            field.click() #clicking the field to ensure it is active/focused before clearing and sending keys-some frameworks like React require the field to be focused before sending keys
            field.clear()
            field.send_keys(title)
            self.wait.until(lambda d: self.driver.find_element(*self.CREATE_NOTE_FORM_TITLE).get_attribute("value") == title)
        self.retry_on_stale(do_enter)

    def enter_note_form_description(self, description):
        def do_enter():
            field = self.wait_for_clickable(self.CREATE_NOTE_FORM_DESCRIPTION)
            field.click() #to force browser focus 
            field.clear()
            field.send_keys(description)
            self.wait.until(lambda d: self.driver.find_element(*self.CREATE_NOTE_FORM_DESCRIPTION).get_attribute("value") == description) #ensures that the input actually registered as some frameworks like React may not immediately reflect the input value in the DOM
        self.retry_on_stale(do_enter)

    def click_save_note_btn(self):
        old_element = self.driver.find_element(By.TAG_NAME, "body")
        self.safe_click(self.CREATE_NOTE_FORM_CREATE_BTN)
        self.wait_for_page_reload(old_element)
    
    def get_notes_count(self):
        return len(self.driver.find_elements(*self.NOTES_LIST))

    def mark_note_complete(self):
        self.safe_click(self.MARK_COMPLETE)

    def note_completion_verification(self):
        checkbox = self.wait_for_element(self.MARK_COMPLETE)
        return bool(checkbox.get_attribute("checked"))

    def click_delete_note_btn(self):
        self.safe_click(self.DELETE_NOTE_BTN)
        self.wait_for_element(self.DELETE_MODAL)

    def clear_previous_notes(self):
        # while loops ends when the list gets empty (false)
        while self.is_element_visible(self.DELETE_NOTE_BTN):
            delete_btns = self.driver.find_elements(*self.DELETE_NOTE_BTN)
            self.driver.execute_script("arguments[0].click();", delete_btns[0])
            self.wait_for_element(self.DELETE_MODAL)
            self.safe_click(self.DELETE_CONFIRM_BTN)
            # stale element error occurs as after clicking 1st btn, the list of delete_btns becomes stale, so we need to reassign it to a new list of delete_btns after each deletion
            self.wait.until(EC.invisibility_of_element_located(self.DELETE_MODAL)) #waits for modal to disappear (reason: faced race condition)
            delete_btns = self.driver.find_elements(*self.DELETE_NOTE_BTN)

    def click_delete_note_confirmation_btn(self):
        self.safe_click(self.DELETE_CONFIRM_BTN)

    def delete_modal_gone(self):
        self.wait.until(EC.invisibility_of_element_located(self.DELETE_MODAL))
        self.wait.until(EC.invisibility_of_element_located(self.MODAL_BACKDROP))

    def search_for_note(self, note):
        self.wait_for_element(self.SEARCH_FIELD).send_keys(note)

    def hit_search_btn(self):
        self.safe_click(self.SEARCH_BTN)

    def get_note_title(self):
        title = self.wait_for_given_text_in_element(self.NOTE_CARD_TITLE, "SEARCH_MATCH_NOTE")
        return title

    def verify_page_navigation(self):
        return self.wait_for_url_contains("/notes/app")



