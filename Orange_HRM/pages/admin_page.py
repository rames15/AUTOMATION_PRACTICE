from selenium.webdriver.common.by import By
from core.base_page import BasePage


class AdminPage(BasePage):

    admin_tab = (By.XPATH, "//h6[text()='Admin']")
    user_management_tab = (By.XPATH, "//h6[text()='User Management']")
    job_tab = (By.XPATH, "//span[text()='Job ']")
    organization_tab = (By.XPATH, "//span[text()='Organization ']")
    qualification_tab = (By.XPATH, "//span[text()='Qualifications ']")
    nationalities_tab = (By.XPATH, "//a[text()='Nationalities']")
    corporate_branding_tab = (By.XPATH, "//a[text()='Corporate Branding']")
    configuration_tab = (By.XPATH, "//span[text()='Configuration ']")


    def __init__(self, driver):
        super().__init__(driver)

    def click_admin_tab(self):
        self.click_element(self.admin_tab)

    def click_user_management_tab(self):
        self.click_element(self.user_management_tab)

    def click_job_tab(self):
        self.click_element(self.job_tab)

    def click_organization_tab(self):
        self.click_element(self.organization_tab)

    def click_qualification_tab(self):
        self.click_element(self.qualification_tab)

    def click_nationalities_tab(self):
        self.click_element(self.nationalities_tab)

    def click_corporate_branding_tab(self):
        self.click_element(self.corporate_branding_tab)

    def click_configuration_tab(self):
        self.click_element(self.configuration_tab)  


        