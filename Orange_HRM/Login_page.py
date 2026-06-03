import time 
from selenium import webdriver
from selenium.webdriver.common.by import By

def launch_website_and_verify():
    driver = webdriver.Chrome()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.maximize_window()

    time.sleep(3)

    driver.find_element(By.XPATH, "//input[@name='username']").send_keys("Admin")
    driver.find_element(By.XPATH, "//input[@name='password']").send_keys("admin123")
    driver.find_element(By.XPATH, "//button[text()=' Login ']").click()

    time.sleep(4)

    wrong_password_element = driver.find_elements(By.XPATH, "//p[text()='Invalid credentials']")


    if len(wrong_password_element) > 0:
        print("Login Failed")


        driver.find_element(By.XPATH, "//p[text()='Forgot your password? ']").click()
    
        print("Forget your password page opened")
        time.sleep(5)

    else:
        driver.find_element(By.XPATH, "//input[@placeholder='Search']").is_displayed()
        print("Login Successful") 


    time.sleep(4)
    driver.find_element(By.XPATH, "//input[@placeholder='Search']").send_keys("")
    driver.find_element(By.XPATH, "//span[text()='Admin']").click()

    assert driver.find_element(By.XPATH, "//span[text()='User Management ']").is_displayed(), "User Management is not displayed"
    print("User Management is displayed")
    assert driver.find_element(By.XPATH, "//span[text()='Job ']").is_displayed(), "Job is not displayed"
    print("Job is displayed")
    assert driver.find_element(By.XPATH, "//span[text()='Organization ']").is_displayed(), "Organization is not displayed"
    print("Organization is displayed")
    assert driver.find_element(By.XPATH, "//span[text()='Qualifications ']").is_displayed(), "Qualification is not displayed"
    print("Qualification is displayed")
    assert driver.find_element(By.XPATH, "//span[text()='More ']").is_displayed(), "More is not displayed"
    print("More is displayed")

    time.sleep(5)
    driver.close()

launch_website_and_verify()
