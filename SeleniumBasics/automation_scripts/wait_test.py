"""
Hands-On 5 - Task 2
WebDriverWait and Expected Conditions

Concepts Covered:
1. Explicit Wait
2. visibility_of_element_located()
3. element_to_be_clickable()
4. Fluent Wait
5. poll_frequency
6. ignored_exceptions

Difference:

time.sleep()
- Fixed waiting time
- Slower execution
- Less reliable

Explicit Wait:
- Waits until a condition is satisfied
- Faster on fast systems
- Reliable on slow systems
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.common.exceptions import NoSuchElementException

from webdriver_manager.chrome import ChromeDriverManager

import time


# -----------------------------
# Launch Browser
# -----------------------------

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.maximize_window()


# Open Selenium Playground
driver.get(
    "https://www.lambdatest.com/selenium-playground/"
)


# Open Bootstrap Alerts page
driver.find_element(
    By.LINK_TEXT,
    "Bootstrap Alerts"
).click()



# =====================================================
# STEP 36
# WebDriverWait + visibility_of_element_located()
# =====================================================

print("=" * 60)
print("STEP 36 - Explicit Wait")
print("=" * 60)


wait = WebDriverWait(driver, 10)


# Wait until Success Message button is clickable
success_button = wait.until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, ".btn-success-auto")
    )
)


success_button.click()


# Wait until success alert becomes visible
success_alert = wait.until(
    EC.visibility_of_element_located(
        (By.CSS_SELECTOR, ".alert-success-auto")
    )
)


print("Success Alert Displayed")

print("Alert Text:",
      success_alert.text)


# Assert alert text contains success
assert "success" in success_alert.text.lower()


print("Step 36 Passed")



# =====================================================
# STEP 37
# Compare time.sleep() and Explicit Wait
# =====================================================


print("\n" + "=" * 60)
print("STEP 37 - Timing Comparison")
print("=" * 60)



# -------- time.sleep() --------

driver.refresh()


wait.until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, ".btn-success-auto")
    )
)


start = time.time()


driver.find_element(
    By.CSS_SELECTOR,
    ".btn-success-auto"
).click()


# Fixed wait
time.sleep(3)


sleep_time = time.time() - start


print(
    "Using time.sleep():",
    round(sleep_time, 2),
    "seconds"
)



# -------- Explicit Wait --------


driver.refresh()


wait.until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, ".btn-success-auto")
    )
)


start = time.time()


driver.find_element(
    By.CSS_SELECTOR,
    ".btn-success-auto"
).click()



wait.until(
    EC.visibility_of_element_located(
        (By.CSS_SELECTOR, ".alert-success-auto")
    )
)


explicit_time = time.time() - start



print(
    "Using Explicit Wait:",
    round(explicit_time, 2),
    "seconds"
)



# Explanation:
# time.sleep() always waits full time.
# Explicit wait stops immediately when condition is satisfied.



# =====================================================
# STEP 38
# element_to_be_clickable()
# =====================================================


print("\n" + "=" * 60)
print("STEP 38 - Clickable Wait")
print("=" * 60)



driver.refresh()



button = wait.until(
    EC.element_to_be_clickable(
        (By.CSS_SELECTOR, ".btn-success-auto")
    )
)


button.click()


print(
    "Button clicked successfully"
)



# Difference:
#
# visibility_of_element_located()
# - Element exists in DOM
# - Element is visible
#
#
# element_to_be_clickable()
# - Element exists
# - Element is visible
# - Element is enabled
# - Element is not blocked



# =====================================================
# STEP 39
# Fluent Wait
# =====================================================


print("\n" + "=" * 60)
print("STEP 39 - Fluent Wait")
print("=" * 60)



driver.get(
    "https://www.lambdatest.com/selenium-playground/table-sort-search-demo"
)



# Fluent Wait
# Maximum wait = 10 seconds
# Poll every 500 milliseconds
# Ignore NoSuchElementException


fluent_wait = WebDriverWait(
    driver,
    timeout=10,
    poll_frequency=0.5,
    ignored_exceptions=[
        NoSuchElementException
    ]
)



# Wait for dynamic table row

row = fluent_wait.until(
    EC.presence_of_element_located(
        (
            By.XPATH,
            "//table/tbody/tr[1]"
        )
    )
)



print("First Row Data:")

print(row.text)



print("\nHands-On 5 Task 2 Completed Successfully")



# Close browser

driver.quit()