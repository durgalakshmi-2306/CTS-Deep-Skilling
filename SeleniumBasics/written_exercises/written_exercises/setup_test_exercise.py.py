"""
Hands-On 4: Selenium Architecture and Environment Setup

WebDriver:
- WebDriver is a Selenium component that automates browser actions.
- It communicates with the browser through ChromeDriver.

Selenium Grid:
- Selenium Grid allows tests to run on multiple browsers and machines in parallel.

Selenium IDE:
- Selenium IDE is a browser extension used to record and replay test cases.
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Launch Chrome browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open the LambdaTest Selenium Playground
driver.get("https://www.lambdatest.com/selenium-playground/")

# Implicit wait
# Implicit wait applies globally to all elements.
# Explicit waits are generally preferred because they wait only for
# specific elements when needed.
driver.implicitly_wait(10)

# Print the page title
print("Page Title:", driver.title)

# Close the browser
driver.quit()