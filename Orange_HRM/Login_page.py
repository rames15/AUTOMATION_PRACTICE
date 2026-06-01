import time 
from selenium import webdriver
from selenium.webdriver.common.by import By

def launch_website_and_verify():
    driver = webdriver.Chrome()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.maximize_window()

    # time.sleep(3)
    driver.implicitly_wait(5)

    driver.find_element(By.XPATH, "//input[@name='username']").send_keys("Admin")
    driver.find_element(By.XPATH, "//input[@name='password']").send_keys("admin123")
    driver.find_element(By.XPATH, "//button[text()=' Login ']").click()

    driver.implicitly_wait(5)


    if "Invalid credentials" in driver.page_source:
        print("Login Failed")


        driver.find_element(By.XPATH, "//p[text()='Forgot your password? ']").click()
    
        print("Forget your password page opened")
        time.sleep(5)

    else:
        print("Login Successful") 


    driver.implicitly_wait(5)
    driver.find_element(By.XPATH, "//input[@placeholder='Search']").send_keys("")
    driver.find_element(By.XPATH, "//span[text()='Admin']").click()

    time.sleep(5)
    # driver.implicitly_wait(10)
    driver.close()

launch_website_and_verify()
