from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By     
import time

def launch_website_and_verify():
    driver = webdriver.Chrome()
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()
    driver.find_element(By.ID, "firstName").send_keys("Ramesh")
    driver.find_element(By.ID, "lastName").send_keys("Prasad")
    driver.find_element(By.ID, "userEmail").send_keys("ramesh@gmail.com")
    driver.find_element(By.ID, "gender-radio-1").click()
    driver.find_element(By.ID, "userNumber").send_keys("0123456789")
    # driver.find_element(By.ID, "dateOfBirthInput").send_keys("25 May 2026")
    subject = driver.find_element(By.ID, "subjectsInput")
    subject.send_keys("Computer")
    subject.send_keys(Keys.ENTER)

    # driver.find_element(By.ID, "hobbies-checkbox-2").click()
    # driver.find_element(By.ID, "uploadPicture").click()
    driver.find_element(By.ID, "currentAddress").send_keys("Maligaon")
    # driver.find_element(By.ID, "currentAddress").send_keys(Keys.ENTER)
    assert driver.find_element(By.ID, "react-select-3-live-region").is_displayed(), "State dropdown is not displayed"
    
    driver.implicitly_wait(10)  # Wait for the dropdown to be interactableclear
    print("State dropdown is displayed and interactable.")
    element = driver.find_element(By.ID, "react-select-3-input")
    time.sleep(2)  # Wait for the input field to be ready
    element.send_keys("Haryana")
    element.send_keys(Keys.ENTER)

    element2= driver.find_element(By.ID, "react-select-4-input")
    element2.send_keys("karnal")
    element2.send_keys(Keys.ENTER)
    time.sleep(5)  # Wait for the dropdown options to load



    # driver.find_element(By.XPATH, "//div[text()='Haryana']").click()
    driver.find_element(By.ID, "submit").click()
    time.sleep(5)  # Wait for the form submission to complete

    driver.close()

launch_website_and_verify()