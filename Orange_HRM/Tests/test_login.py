"""
Test cases for login functionality
"""
import pytest
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from conftest import URL


class TestLogin:
    """Login test cases"""

    def test_login_success(self, driver):
        """Test successful login"""
        login_page = LoginPage(driver)
        login_page.open_page(URL)
        login_page.login("Admin", "admin123")

        # Verify successful login by checking for search element
        assert driver.find_element(
            By.XPATH,
            "//input[@placeholder='Search']"
        ).is_displayed()

        print("Login Successful")