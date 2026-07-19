"""
Hands-On 5 - Task 2

Parameterisation, Reporting and Screenshot on Failure

Topics:
1. pytest.mark.parametrize
2. HTML reporting
3. Screenshot on failure
4. Session fixture
5. Dropdown selection
"""

import pytest

from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.support.ui import Select



# =====================================================
# Step 45
# Parameterised Simple Form Submission Test
# =====================================================


@pytest.mark.parametrize(
    "message",
    [
        "Hello",
        "Selenium Automation",
        "12345"
    ]
)
def test_simple_form_submission(
        driver,
        base_url,
        message
):

    driver.get(base_url)


    # Open Simple Form Demo

    driver.find_element(
        By.LINK_TEXT,
        "Simple Form Demo"
    ).click()


    wait = WebDriverWait(
        driver,
        10
    )


    # Enter message

    input_box = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "user-message")
        )
    )


    input_box.clear()

    input_box.send_keys(message)



    # Click Show Message

    driver.find_element(
        By.ID,
        "showInput"
    ).click()



    # Wait for displayed message

    output = wait.until(
        EC.presence_of_element_located(
            (By.ID, "message")
        )
    )


    # Assertion

    assert output.text.strip() == message





# =====================================================
# Step 43
# Checkbox Interaction Test
# =====================================================


def test_checkbox_demo(
        driver,
        base_url
):

    driver.get(base_url)


    # Open Checkbox Demo

    driver.find_element(
        By.LINK_TEXT,
        "Checkbox Demo"
    ).click()



    wait = WebDriverWait(
        driver,
        10
    )



    checkbox = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "(//input[@type='checkbox'])[1]"
            )
        )
    )



    # Select checkbox

    checkbox.click()


    wait.until(
        lambda d: checkbox.is_selected()
    )


    assert checkbox.is_selected()



    # Deselect checkbox

    checkbox.click()


    wait.until(
        lambda d: not checkbox.is_selected()
    )


    assert not checkbox.is_selected()





# =====================================================
# Step 49
# Dropdown Selection Test
# =====================================================


def test_dropdown_selection(
        driver,
        base_url
):

    driver.get(base_url)



    # Open Select Dropdown List

    driver.find_element(
        By.LINK_TEXT,
        "Select Dropdown List"
    ).click()



    dropdown = Select(
        driver.find_element(
            By.ID,
            "select-demo"
        )
    )



    # Select Wednesday

    dropdown.select_by_visible_text(
        "Wednesday"
    )



    selected_option = (
        dropdown.first_selected_option.text
    )


    assert selected_option == "Wednesday"