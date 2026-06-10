"""
Test cases for dashboard functionality
"""
import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from conftest import URL


class TestDashboard:
    """Dashboard test cases"""

    def test_dashboard_displayed(self, driver):
        """Test that dashboard elements are displayed after login"""
        # Login first
        login_page = LoginPage(driver)
        login_page.open_page(URL)
        login_page.login("Admin", "admin123")

        # Verify dashboard
        dashboard_page = DashboardPage(driver)
        assert dashboard_page.timeline_card().is_displayed()
        assert dashboard_page.get_time_at_work_card().is_displayed()
        assert dashboard_page.get_my_actions_card().is_displayed()
        assert dashboard_page.get_quick_launch_button().is_displayed()
        assert dashboard_page.get_profile_dropdown().is_displayed()



        # add other assertions for different dashboard elements as needed
        #  create admin page 
        # create admin tests
