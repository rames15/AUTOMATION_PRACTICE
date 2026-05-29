from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.action_chains import ActionChains



def launch_website_and_verify():
    driver = webdriver.Chrome()
    driver.get("https://demoqa.com/buttons")
    driver.maximize_window()
    # driver.implicitly_wait(10)
    time.sleep(3)
    
    double_button = driver.find_element(By.ID, "doubleClickBtn")
    ActionChains(driver).double_click(double_button).perform()
    text_message = driver.find_element(By.ID, "doubleClickMessage")
    assert text_message.text == "You have done a double click"

    time.sleep(1.5)


    right_click_button = driver.find_element(By.ID, "rightClickBtn")
    ActionChains(driver).context_click(right_click_button).perform()
    right_click_message = driver.find_element(By.ID, "rightClickMessage")
    assert right_click_message.text == "You have done a right click"


    dynamic_click = driver.find_element(By.XPATH, "//button[text()='Click Me']")
    dynamic_click.click()
    dynamic_click_message = driver.find_element(By.ID, "dynamicClickMessage")
    assert dynamic_click_message.text == "You have done a dynamic click"


    time.sleep(3)
    driver.close()

launch_website_and_verify()