from selenium.webdriver.common.by import By
from core.base_page import BasePage


class LoginPage(BasePage):
    """Login page object model"""

    # Locators
    USERNAME_TEXTBOX = (By.NAME, "username")
    PASSWORD_TEXTBOX = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")

    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self, url):
        """Navigate to the login page"""
        self.driver.get(url)

    def enter_username(self, username):
        """Enter username in the username textbox"""
        self.send_keys(self.USERNAME_TEXTBOX, username)

    def enter_password(self, password):
        """Enter password in the password textbox"""
        self.send_keys(self.PASSWORD_TEXTBOX, password)

    def click_login(self):
        """Click the login button"""
        self.click_element(self.LOGIN_BUTTON)

    def login(self, username, password):
        """Complete login with username and password"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()