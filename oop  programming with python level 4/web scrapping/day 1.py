import requests

from bs4 import BeautifulSoup

url = 'https://student.vnsc.edu.bd/Account/Login'

response = requests.get(url)   

print(response.status_code)

soup = BeautifulSoup(response.text,'html.parser')

content = soup.find("h1")

print(content.text)

