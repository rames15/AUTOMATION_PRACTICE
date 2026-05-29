from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def launch_website_and_verify():
    driver = webdriver.Chrome()
    driver.get("https://demoqa.com/radio-button")
    driver.maximize_window()
    driver.find_element(By.ID, "yesRadio").click()
    assert driver.find_element(By.CLASS_NAME, "text-success").is_displayed(), "Radio Button Decline"
    print("Radio Button Selection Completted")

    time.sleep(5)
    driver.close()

launch_website_and_verify()
    