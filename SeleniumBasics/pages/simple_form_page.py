from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SimpleFormPage(BasePage):

    MESSAGE_INPUT = (
        By.ID,
        "user-message"
    )

    SUBMIT_BUTTON = (
        By.ID,
        "showInput"
    )

    DISPLAY_MESSAGE = (
        By.ID,
        "message"
    )


    def enter_message(self, text):

        element = self.wait_for_element(
            self.MESSAGE_INPUT
        )

        element.clear()
        element.send_keys(text)



    def click_submit(self):

        button = WebDriverWait(
            self.driver,
            10
        ).until(
            EC.element_to_be_clickable(
                self.SUBMIT_BUTTON
            )
        )

        button.click()



    def get_displayed_message(self):

        element = WebDriverWait(
            self.driver,
            10
        ).until(
            EC.presence_of_element_located(
                self.DISPLAY_MESSAGE
            )
        )

        return element.text