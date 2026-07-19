from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.maximize_window()


driver.get(
    "https://www.lambdatest.com/selenium-playground/input-form-demo/"
)


print("========== INPUT ELEMENTS ==========")

inputs = driver.find_elements(By.TAG_NAME, "input")


for i, element in enumerate(inputs, start=1):

    print("\nInput", i)

    print(
        "ID:",
        element.get_attribute("id")
    )

    print(
        "Name:",
        element.get_attribute("name")
    )

    print(
        "Type:",
        element.get_attribute("type")
    )

    print(
        "Placeholder:",
        element.get_attribute("placeholder")
    )


print("\n========== TEXTAREAS ==========")

textareas = driver.find_elements(By.TAG_NAME, "textarea")


for i, element in enumerate(textareas, start=1):

    print("\nTextarea", i)

    print(
        "ID:",
        element.get_attribute("id")
    )

    print(
        "Name:",
        element.get_attribute("name")
    )


print("\n========== BUTTONS ==========")

buttons = driver.find_elements(By.TAG_NAME, "button")


for button in buttons:

    print(
        "Text:",
        button.text,
        "ID:",
        button.get_attribute("id"),
        "Class:",
        button.get_attribute("class")
    )


driver.quit()