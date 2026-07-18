from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup

driver = webdriver.Chrome()

driver.get("https://www.bing.com/")

search_box = driver.find_element(By.NAME,'q')

search_box.send_keys("python")
search_box.send_keys(Keys.RETURN)



html = driver.page_source

soup = BeautifulSoup(html,'html.parser')

a = soup.find_all('a')

for links in a:

    href = links.get('href')
    text = links.get

    print(f"link:{href}, text:{text}")



input("Press Enter to close the program")

driver.quit()