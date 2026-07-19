"""
Hands-On 7
Page Object Model Full Test Suite

Tests contain:
- Test flow
- Assertions

Page classes contain:
- Locators
- Selenium interactions
"""


from pages.simple_form_page import SimpleFormPage
from pages.checkbox_page import CheckboxPage
from pages.dropdown_page import DropdownPage
from pages.input_form_page import InputFormPage



# =====================================================
# Test 1: Simple Form Submission using POM
# =====================================================

def test_simple_form_submission(driver, base_url):

    page = SimpleFormPage(driver)

    page.navigate_to(
        base_url + "simple-form-demo/"
    )

    page.enter_message(
        "Hello Selenium"
    )

    page.click_submit()

    result = page.get_displayed_message()

    assert result == "Hello Selenium"




# =====================================================
# Test 2: Checkbox Demo using POM
# =====================================================

def test_checkbox_demo(driver, base_url):

    page = CheckboxPage(driver)

    page.navigate_to(
        base_url + "checkbox-demo/"
    )

    page.check_option(1)

    assert page.is_option_checked(1)


    page.uncheck_option(1)

    assert not page.is_option_checked(1)




# =====================================================
# Test 3: Dropdown Selection using POM
# =====================================================

def test_dropdown_selection(driver, base_url):

    page = DropdownPage(driver)

    page.navigate_to(
        base_url + "select-dropdown-demo/"
    )

    page.select_day(
        "Wednesday"
    )




# =====================================================
# Test 4: Input Form Submit using POM
# =====================================================

def test_input_form_submit(driver, base_url):

    page = InputFormPage(driver)


    page.navigate_to(
        base_url + "input-form-demo/"
    )


    page.fill_form(
        "Durga",
        "durga@gmail.com",
        "9876543210",
        "Chennai"
    )


    page.submit_form()


    message = page.get_success_message()


    assert "thanks for contacting us" in message.lower()




# =====================================================
# POM Explanation
# =====================================================

"""
POM Benefit:

In a flat Selenium script:

driver.find_element(By.ID,"submit").click()


If the Submit button ID changes:

submit  --->  btn-submit


we need to update the locator in every test file.


In Page Object Model:

The locator is stored only inside the Page Class.

Example:

SUBMIT_BUTTON = (By.ID,"submit")


If UI changes, update only the Page Class.


Advantages:

1. Maintainability
2. Reusability
3. Readability
4. Less duplicate code
5. Easy debugging
"""