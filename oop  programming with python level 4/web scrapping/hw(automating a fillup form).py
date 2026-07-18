from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

import time


driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

name = driver.find_element(By.NAME,'my-text-id')
driver.send_keys("Shaan")

password = driver.find_element(By.NAME,'my-password')
driver.send_keys("Password")

textarea = driver.find_element(By.NAME,"my-textarea")
driver.send_keys("hello i am shaan and i love coding.")

dropdown = driver.find_element(By.NAME,'my-select')
driver.select_by_visible_text("Two")

input("Press Enter to Exit:")
driver.exit()
