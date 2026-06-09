from Orange_HRM.pages.login_page import LoginPage
from selenium.webdriver.common.by import By


def test_login(driver):

    driver.get(
        "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    )

    login_page = LoginPage(driver)

    login_page.login("Admin", "admin123")

    assert driver.find_element(
        By.XPATH,
        "//input[@placeholder='Search']"
    ).is_displayed()

    print("Login Successful")