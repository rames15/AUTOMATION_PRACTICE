"""
Base Page class containing common methods for all page objects
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Base class for all page objects"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        """Find and return an element"""
        return self.driver.find_element(*locator)

    def find_elements(self, locator):
        """Find and return multiple elements"""
        return self.driver.find_elements(*locator)

    def click_element(self, locator):
        """Click on an element"""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def send_keys(self, locator, text):
        """Send keys to an element"""
        self.wait.until(EC.presence_of_element_located(locator)).send_keys(text)

    def get_element_text(self, locator):
        """Get text from an element"""
        return self.wait.until(EC.presence_of_element_located(locator)).text

    def is_element_displayed(self, locator):
        """Check if element is displayed"""
        try:
            return self.find_element(locator).is_displayed()
        except:
            return False

    def wait_for_element_visible(self, locator, timeout=10):
        """Wait for element to be visible"""
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def clear_field(self, locator):
        """Clear a text field"""
        element = self.wait.until(EC.presence_of_element_located(locator))
        element.clear()
