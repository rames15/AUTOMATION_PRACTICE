from selenium.webdriver.common.by import By
from core.base_page import BasePage


class DashboardPage(BasePage):
    """Dashboard page object model"""

    # Locators
    TIME_AT_WORK_TEXT = (By.XPATH, "//p[text()='Time at Work']")
    MY_ACTIONS_TEXT = (By.XPATH, "//p[text()='My Actions']")
    QUICK_LAUNCH_BUTTON = (By.XPATH, "//button[text()='Quick Launch']")
    BUZZ_LATEST_POSTS_TEXT = (By.XPATH, "//p[text()='Buzz Latest Posts']")
    EMPLOYEES_ON_LEAVE_TODAY_TEXT = (By.XPATH, "//p[text()='Employees on Leave Today']")
    EMPLOYEE_DISTRIBUTION_BY_LOCATION = (By.XPATH, "//p[text()='Employee Distribution by Location']")
    UPGRADE_BUTTON = (By.XPATH, "//button[text()=' Upgrade']")
    PROFILE_DROPDOWN = (By.XPATH, "//p[text()='Jahnavi Kattamreddy']")

    def __init__(self, driver):
        super().__init__(driver)

    def timeline_card(self):
        """Get the Time at Work card element"""
        return self.wait_for_element_visible(self.TIME_AT_WORK_TEXT)

    def get_time_at_work_card(self):
        """Get Time at Work card"""
        return self.find_element(self.TIME_AT_WORK_TEXT)

    def get_my_actions_card(self):
        """Get My Actions card"""
        return self.find_element(self.MY_ACTIONS_TEXT)

    def click_quick_launch_button(self):
        """Click the Quick Launch button"""
        self.click_element(self.QUICK_LAUNCH_BUTTON)

    def get_profile_dropdown(self):
        """Get the profile dropdown element"""
        return self.find_element(self.PROFILE_DROPDOWN)

    

    admin_click = (By.XPATH, "//span[text()='Admin']")

    def admin_click_button(self):
        self.click_element(self.admin_click)