"""
Pytest configuration and fixtures for Orange HRM automation tests
"""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Test configuration
URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
TIMEOUT = 10
IMPLICIT_WAIT = 5


@pytest.fixture(scope="function")
def driver():
    """
    Fixture to provide a Chrome WebDriver instance for each test
    """
    chrome_options = Options()
    # Uncomment below for headless mode
    # chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    driver.implicitly_wait(IMPLICIT_WAIT)

    yield driver

    # Teardown
    driver.quit()
  