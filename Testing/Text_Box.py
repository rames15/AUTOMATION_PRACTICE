# Istall selenium with given command
# pip install selenium

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def launch_website_and_verify():
    driver = webdriver.Chrome()
    driver.get("https://demoqa.com/text-box")
    driver.maximize_window()
    driver.find_element(By.ID, "userName").send_keys("Ramesh Prasad")
    driver.find_element(By.ID, "userEmail").send_keys("ramesh123@gmail.com")
    driver.find_element(By.ID, "currentAddress").send_keys("Maligaon Guwahati")
    driver.find_element(By.ID, "permanentAddress").send_keys("Maligaon Guwahati")
    driver.find_element(By.ID, "submit").click()
    assert driver.find_element(By.ID, "output").is_displayed(), "Form not Submitted"
    print("Successfully Submitted")


    time.sleep(5)
    driver.close()

launch_website_and_verify()