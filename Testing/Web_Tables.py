from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def launch_website_and_verify():
    driver = webdriver.Chrome()
    driver.get("https://demoqa.com/webtables")
    driver.maximize_window()
    time.sleep(3)
    driver.find_element(By.ID, "addNewRecordButton").click()
    time.sleep(5)
    driver.find_element(By.ID, "firstName").send_keys("Ramesh")
    driver.find_element(By.ID, "lastName").send_keys("Prasad")
    driver.find_element(By.ID, "userEmail").send_keys("ramesh123@gmail.com")
    driver.find_element(By.ID, "age").send_keys("29")
    driver.find_element(By.ID, "salary").send_keys("00000")
    driver.find_element(By.ID, "department").send_keys("Accounts")
    driver.find_element(By.ID, "submit").click()
    # assert driver.find_element(By.CLASS_NAME, "text-success").is_displayed(), "Radio Button Decline"
    # print("Radio Button Selection Completted")

    time.sleep(5)
    driver.close()

launch_website_and_verify()
    