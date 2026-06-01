from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def launch_website_and_verify():
    driver = webdriver.Chrome()
    driver.get("https://demoqa.com/links")
    driver.maximize_window()

    # time.sleep(3)
    


    driver.find_element(By.ID, "simpleLink").click()
    time.sleep(4)
    window = driver.window_handles
    print("window ID's: ", window )
    driver.switch_to.window(window[0])
    time.sleep(2)
    driver.switch_to.window(window[1])
    # driver.close()

    # driver.switch_to.window(window[0])
    assert driver.title == "demosite"

    
    time.sleep(2)
    # driver.close()

# you continue from here to click on the other links and verify them as well

    # driver.find_element(By.ID, "dynamicLink").click()
    # time.sleep(2)
    # driver.switch_to.window(main_window)
    # time.sleep(2)

    # driver.find_element(By.ID, "created").click()
    # time.sleep(2)
    # driver.switch_to.window(main_window)
    # assert driver.find_element(By.ID, "linkResponse").is_displayed, "Link has responded with staus "
    # time.sleep(2)


    # driver.find_element(By.ID, "no-content").click()
    # time.sleep(2)
    # driver.switch_to.window(main_window)
    # time.sleep(2)

    # driver.find_element(By.ID, "moved").click()
    # time.sleep(2)
    # driver.switch_to.window(main_window)
    # time.sleep(2)

    # driver.find_element(By.ID, "bad-request").click()
    # time.sleep(2)
    # driver.switch_to.window(main_window)
    # time.sleep(2)


    # driver.find_element(By.ID, "unauthorized").click()
    # time.sleep(2)
    # driver.switch_to.window(main_window)
    # time.sleep(2)


    # driver.find_element(By.ID, "forbidden").click()
    # time.sleep(2)
    # driver.switch_to.window(main_window)
    # time.sleep(2)


    # driver.find_element(By.ID, "invalid-url").click()
    # time.sleep(2)
    # driver.switch_to.window(main_window)
    # time.sleep(2)



    



    time.sleep(5)
    driver.close()


launch_website_and_verify()