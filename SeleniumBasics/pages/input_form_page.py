from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class InputFormPage(BasePage):

    # Locators

    NAME = (
        By.ID,
        "name"
    )

    EMAIL = (
        By.ID,
        "inputEmail4"
    )

    PASSWORD = (
        By.ID,
        "inputPassword4"
    )

    COMPANY = (
        By.ID,
        "company"
    )

    WEBSITE = (
        By.ID,
        "websitename"
    )

    CITY = (
        By.ID,
        "inputCity"
    )

    ADDRESS1 = (
        By.ID,
        "inputAddress1"
    )

    ADDRESS2 = (
        By.ID,
        "inputAddress2"
    )

    STATE = (
        By.ID,
        "inputState"
    )

    ZIP = (
        By.ID,
        "inputZip"
    )

    SUBMIT_BUTTON = (
        By.XPATH,
        "//button[contains(text(),'Submit')]"
    )


    SUCCESS_MESSAGE = (
        By.CLASS_NAME,
        "success-msg"
    )


    def fill_form(self, name, email, phone, address):

        wait = WebDriverWait(
            self.driver,
            10
        )


        wait.until(
            EC.visibility_of_element_located(
                self.NAME
            )
        ).send_keys(name)


        self.driver.find_element(
            *self.EMAIL
        ).send_keys(email)


        self.driver.find_element(
            *self.PASSWORD
        ).send_keys("Password@123")


        self.driver.find_element(
            *self.COMPANY
        ).send_keys("Test Company")


        self.driver.find_element(
            *self.WEBSITE
        ).send_keys("test.com")


        self.driver.find_element(
            *self.CITY
        ).send_keys("Chennai")


        self.driver.find_element(
            *self.ADDRESS1
        ).send_keys(address)


        self.driver.find_element(
            *self.ADDRESS2
        ).send_keys(address)


        self.driver.find_element(
            *self.STATE
        ).send_keys("Tamil Nadu")


        self.driver.find_element(
            *self.ZIP
        ).send_keys("600001")



    def submit_form(self):

        button = WebDriverWait(
            self.driver,
            10
        ).until(
            EC.element_to_be_clickable(
                self.SUBMIT_BUTTON
            )
        )

        button.click()



    def get_success_message(self):

        message = WebDriverWait(
            self.driver,
            10
        ).until(
            EC.visibility_of_element_located(
                self.SUCCESS_MESSAGE
            )
        )

        return message.text