import pytest

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


# Session-scoped fixture for common URL
@pytest.fixture(scope="session")
def base_url():
    return "https://www.lambdatest.com/selenium-playground/"


# Browser setup and teardown
@pytest.fixture(scope="function")
def driver():

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        )
    )

    driver.maximize_window()

    # Setup completed, send driver to test
    yield driver

    # Teardown
    driver.quit()



# Screenshot capture when test fails
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:

            test_name = item.name

            screenshot_name = (
                f"{test_name}_failure.png"
            )

            driver.save_screenshot(
                screenshot_name
            )

            print(
                f"\nScreenshot saved: {screenshot_name}"
            )