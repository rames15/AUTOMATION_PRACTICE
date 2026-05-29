from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def launch_website_and_verify():
    driver = webdriver.Chrome()
    driver.get("https://demoqa.com/checkbox")
    driver.maximize_window()
    