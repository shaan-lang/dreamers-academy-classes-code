import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://en.wikipedia.org/wiki/2026_FIFA_World_Cup"

headers = {"User-Agent":"Mozilla/5.0"}

response = requests.get(url,headers=headers)

print(response.status_code)


soup = BeautifulSoup(response.text,'html.parser')

links = soup.find_all('a')





