"""
Comprehensive guide to using this Page Object Model framework
"""

# ============================================================================
# PAGE OBJECT MODEL (POM) PRINCIPLES APPLIED
# ============================================================================

## 1. LOCATOR MANAGEMENT
# ✅ All locators defined as class constants at the top
# ✅ Use UPPERCASE naming convention
# ✅ Use tuples with (By.STRATEGY, "locator_value")

# Example from login_page.py:
class LoginPageExample:
    USERNAME_TEXTBOX = (By.NAME, "username")
    PASSWORD_TEXTBOX = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")


## 2. PAGE OBJECT INHERITANCE
# ✅ All page objects inherit from BasePage
# ✅ BasePage provides common methods
# ✅ Reduces code duplication

# Good:
class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

# Avoid:
class BadLoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # Duplicated!


## 3. ELEMENT INTERACTION METHODS
# ✅ Name methods based on user actions
# ✅ Each method should do one thing
# ✅ Return values only when needed for assertions

# Good:
def click_login(self):
    """Click the login button"""
    self.click_element(self.LOGIN_BUTTON)

def enter_username(self, username):
    """Enter username in the username field"""
    self.send_keys(self.USERNAME_TEXTBOX, username)

# Avoid:
def user_interaction(self):
    # Too vague, unclear what this does
    pass


## 4. TEST ORGANIZATION
# ✅ Organize tests into classes
# ✅ Use descriptive test method names
# ✅ One assertion per test or related assertions

# Good:
class TestLogin:
    def test_login_success_with_valid_credentials(self, driver):
        """Test successful login with valid credentials"""
        # Arrange, Act, Assert
        pass

    def test_login_failure_with_invalid_credentials(self, driver):
        """Test login failure with invalid credentials"""
        pass

# Avoid:
def test_login(driver):
    """Too generic, unclear what's being tested"""
    pass


## 5. USING BASEPAGE METHODS
# ✅ Leverage BasePage methods to avoid duplication
# ✅ Use explicit waits from BasePage

from core.base_page import BasePage

class ExamplePage(BasePage):
    ELEMENT = (By.ID, "example")
    
    def interact_with_element(self):
        # Use BasePage methods
        self.click_element(self.ELEMENT)
        self.send_keys(self.ELEMENT, "text")
        text = self.get_element_text(self.ELEMENT)
        is_visible = self.is_element_displayed(self.ELEMENT)


## 6. FIXTURE AND CONFTEST USAGE
# ✅ Define fixtures in conftest.py
# ✅ Use function-scoped fixtures for page objects
# ✅ Let fixtures handle setup and teardown

# Good (in conftest.py):
@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

# Usage in tests:
def test_example(driver):  # driver fixture injected automatically
    page = LoginPage(driver)
    page.open_page(URL)


## 7. EXPLICIT WAITS
# ✅ Always use explicit waits
# ✅ BasePage provides wait methods
# ✅ Avoid implicit wait alone

# Good:
def timeline_card(self):
    """Get the Time at Work card element"""
    return self.wait_for_element_visible(self.TIME_AT_WORK_TEXT)

# Avoid:
def timeline_card(self):
    """Direct find without wait"""
    return self.find_element(self.TIME_AT_WORK_TEXT)


## 8. CODE ORGANIZATION PATTERN
# ✅ Follow Arrange-Act-Assert pattern in tests
# ✅ Keep setup separate from action
# ✅ Clear assertions

def test_dashboard_displayed(driver):
    # Arrange
    login_page = LoginPage(driver)
    login_page.open_page(URL)
    
    # Act
    login_page.login("Admin", "admin123")
    dashboard_page = DashboardPage(driver)
    
    # Assert
    assert dashboard_page.timeline_card().is_displayed()


## 9. ADDING NEW PAGES
# Follow this template:

from selenium.webdriver.common.by import By
from core.base_page import BasePage

class NewPage(BasePage):
    """Description of the page"""
    
    # Define all locators as constants
    ELEMENT_NAME = (By.XPATH, "//element_xpath")
    BUTTON_NAME = (By.ID, "button_id")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def action_method(self):
        """Description of the action"""
        self.click_element(self.BUTTON_NAME)
    
    def get_element_method(self):
        """Description of retrieval"""
        return self.get_element_text(self.ELEMENT_NAME)


## 10. ADDING NEW TESTS
# Follow this template:

import pytest
from pages.new_page import NewPage
from conftest import URL

class TestNewFeature:
    """Test cases for new feature"""
    
    def test_scenario_one(self, driver):
        """Test description for scenario one"""
        # Arrange
        page = NewPage(driver)
        
        # Act
        page.action_method()
        
        # Assert
        assert page.get_element_method() == "expected_value"
    
    def test_scenario_two(self, driver):
        """Test description for scenario two"""
        pass


# ============================================================================
# RUNNING TESTS
# ============================================================================

# Run all tests:
# pytest

# Run specific test class:
# pytest Tests/test_login.py::TestLogin

# Run specific test:
# pytest Tests/test_login.py::TestLogin::test_login_success

# Run with verbose output:
# pytest -v

# Run with HTML report:
# pytest --html=report.html

# Run with coverage:
# pytest --cov=pages --cov=core --cov-report=html

# Run only smoke tests:
# pytest -m smoke


# ============================================================================
# COMMON MISTAKES TO AVOID
# ============================================================================

# ❌ DON'T: Hardcode waits
time.sleep(5)

# ✅ DO: Use explicit waits from BasePage
self.wait_for_element_visible(locator)

# ❌ DON'T: Create driver in tests
def test_something():
    driver = webdriver.Chrome()

# ✅ DO: Use fixture
def test_something(driver):
    pass

# ❌ DON'T: Mix page logic with test logic
def test_login(driver):
    username_field = driver.find_element(By.NAME, "username")
    username_field.send_keys("admin")
    # ... too much direct WebDriver usage

# ✅ DO: Use page objects
def test_login(driver):
    login_page = LoginPage(driver)
    login_page.login("admin", "password")

# ❌ DON'T: Multiple assertions unrelated
assert login_successful
assert dashboard_displayed
assert user_name_shown
assert settings_accessible

# ✅ DO: Organize related assertions
assert dashboard_displayed
assert user_name_shown

# ============================================================================
# TIPS FOR SUCCESS
# ============================================================================

# 1. Always use descriptive names
# 2. Keep methods small and focused
# 3. Use constants for locators
# 4. Inherit from BasePage
# 5. Use explicit waits
# 6. Organize tests into classes
# 7. Add docstrings to methods
# 8. Follow DRY (Don't Repeat Yourself)
# 9. Keep page objects focused on the page
# 10. Keep tests focused on behavior

# ============================================================================
# REFERENCE
# ============================================================================

# BasePage Methods Available:
# - find_element(locator) -> WebElement
# - find_elements(locator) -> List[WebElement]
# - click_element(locator) -> None
# - send_keys(locator, text) -> None
# - get_element_text(locator) -> str
# - is_element_displayed(locator) -> bool
# - wait_for_element_visible(locator, timeout=10) -> WebElement
# - clear_field(locator) -> None

# Locator Strategies (from selenium.webdriver.common.by import By):
# - By.ID
# - By.NAME
# - By.CLASS_NAME
# - By.TAG_NAME
# - By.CSS_SELECTOR
# - By.XPATH
# - By.LINK_TEXT
# - By.PARTIAL_LINK_TEXT
