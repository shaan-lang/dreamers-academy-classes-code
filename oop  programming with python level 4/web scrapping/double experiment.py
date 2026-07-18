import requests

from bs4 import BeautifulSoup

import pandas as pd

url = 'https://www.batabd.com/collections/formal-shoes/products/bata-men-castle-mens-dress-1?variant=53383646085488'


headers = {"User-Agent":"Mozilla/5.0"}
response = requests.get(url,headers=headers)
if response.status_code == 200:
    soup = BeautifulSoup(response.text,'html.parser')
    product = soup.find('h1',class_='product-title')
    price = soup.find_all('span',class_='price')


