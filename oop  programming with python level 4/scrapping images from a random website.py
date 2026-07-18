import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
from urllib.parse import urljoin

url = 'https://books.toscrape.com/'

headers = {"User-Agent":"Mozilla/5.0"}

response = requests.get(url,headers=headers)

print(response.status_code)

soup = BeautifulSoup(response.text,'html.parser')

img = soup.find_all_next('img')

folder = 'demo website images scrapping'

os.makedirs(folder,exist_ok=True)
print(f"Beginning the download process in folder:{folder}")

for single_img in img:
    img_src = single_img.get('src')
    if img_src:
        full_url = urljoin(url,img_src)

    response_for_img = requests.get(full_url,headers=headers)

    if response_for_img==200:
        image_files_path = os.path.join(folder)

        with open()



