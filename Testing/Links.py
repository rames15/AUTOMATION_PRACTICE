from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def launch_website_and_verify():
    driver = webdriver.Chrome()
    driver.get("https://demoqa.com/links")
    driver.maximize_window()
    main_window = driver.current_window_handle

    driver.find_element(By.ID, "simpleLink").click()
    time.sleep(5)

    driver.switch_to.window(main_window)

# you continue from here to click on the other links and verify them as well

    # driver.get("https://demoqa.com/links")
    # driver.find_element(By.ID, "dynamicLink").click()
    # time.sleep(5)

    # driver.get("https://demoqa.com/links")
    # driver.find_elements(By.ID, "created").click()
    # time.sleep(3)
    



    time.sleep(5)
    driver.close()

launch_website_and_verify()