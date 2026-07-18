from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


driver = webdriver.Chrome()

driver.get('https://demoqa.com/text-box')

name = driver.find_element(By.ID,'userName')
name.send_keys("Shaan")

email= driver.find_element(By.ID,'userEmail')
email.send_keys("abs@hotmail.com")

c_address = driver.find_element(By.ID,"currentAddress")
c_address.send_keys('Sylhet,Bangladesh')

p_address = driver.find_element(By.ID,'permanentAddress')
p_address.send_keys("Sylhet,Bangladesh")


button = driver.find_element(By.ID,'submit')
button.click()


input("Press Enter to exit.")

driver.quit()