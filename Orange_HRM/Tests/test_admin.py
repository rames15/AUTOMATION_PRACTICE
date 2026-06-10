import pytest
from pages.login_page import LoginPage
from pages.admin_page import AdminPage
from conftest import URL
from pages.dashboard_page import DashboardPage


class TestAdmin:

    def test_admin_tab_displayed(self, driver):

        login_page = LoginPage(driver)
        login_page.open_page(URL)
        login_page.login("Admin", "admin123")

        dashboard_page = DashboardPage(driver)
        dashboard_page.admin_click_button()

        admin_page = AdminPage(driver)

        admin_page.click_admin_tab()
        assert admin_page.click_user_management_tab().is_displayed()
        assert admin_page.click_job_tab().is_displayed()
        assert admin_page.click_organization_tab().is_displayed()
        assert admin_page.click_qualification_tab().is_displayed()
        assert admin_page.click_nationalities_tab().is_displayed()
        assert admin_page.click_corporate_branding_tab().is_displayed()
        assert admin_page.click_configuration_tab().is_displayed()



