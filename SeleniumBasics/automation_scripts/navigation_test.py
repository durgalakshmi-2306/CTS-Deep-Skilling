"""
Hands-On 4 - Task 2
WebDriver Navigation and Window Commands
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import os

# Launch Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Implicit wait
driver.implicitly_wait(10)

# Open Selenium Playground
driver.get("https://www.lambdatest.com/selenium-playground/")

# --------------------------------------------------
# Step 28: Navigate to Simple Form Demo
# --------------------------------------------------

driver.find_element(By.LINK_TEXT, "Simple Form Demo").click()

# Verify URL
assert "simple-form-demo" in driver.current_url

print("Current URL:", driver.current_url)

# Go back
driver.back()

# --------------------------------------------------
# Step 29: Open Google in a new tab
# --------------------------------------------------

driver.execute_script('window.open("https://www.google.com");')

# List all window handles
print("Window Handles:", driver.window_handles)

# Switch to Google tab
driver.switch_to.window(driver.window_handles[1])

# Print title
print("Google Title:", driver.title)

# --------------------------------------------------
# Step 30: Switch back and take screenshot
# --------------------------------------------------

driver.switch_to.window(driver.window_handles[0])

driver.save_screenshot("playground_screenshot.png")

if os.path.exists("playground_screenshot.png"):
    print("Screenshot saved successfully.")
else:
    print("Screenshot was not created.")

# --------------------------------------------------
# Step 31: Window size
# --------------------------------------------------

print("Current Window Size:", driver.get_window_size())

# Consistent window size is important because
# responsive websites change their layout based
# on screen size. Keeping the same size ensures
# consistent test execution.

driver.set_window_size(1280, 800)

print("New Window Size:", driver.get_window_size())

# Close browser
driver.quit()