from selenium import webdriver

driver = webdriver.Chrome()
driver.get('https://en.wikipedia.org/wiki/CS50')

input("Press Enter to close the program")

driver.quit()