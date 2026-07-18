from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

driver.get('https://the-internet.herokuapp.com/login')

name=driver.find_element(By.ID,'username')
name.send_keys("tomsmith")

password = driver.find_element(By.ID,'password')
password.send_keys('SuperSecretPassword!')

button = driver.find_element(By.CLASS_NAME,'radius')
button.click()


input("Press Enter to stop:")
driver.exit()