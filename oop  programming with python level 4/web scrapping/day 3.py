import requests
from bs4 import BeautifulSoup
import os
from urllib.parse import urljoin

url = 'https://dreamers.lead.academy/student/dashboard'

headers = {"User-Agent":"Mozilla/5.0"}

response = requests.get(url,headers=headers)

print(response.status_code)

soup = BeautifulSoup(response.text,'html.parser')

img = soup.find_all('img')

folders = 'webscrapping-imgs'

os.makedirs(folders,exist_ok=True)

print(f'Downloading images in folder:{folders}')

count = 0

for i in img:
    img_src = i.get('src')

    if img_src:
        full_url = urljoin(url,img_src)

    if not img_src:
        continue
    if img_src.endswith('.svg') or img_src.startswith('data'):
        continue

    img_response = requests.get(full_url,headers=headers)
    print(img_response.status_code)

    if img_response.status_code == 200:
        count = count+1

        file_path = os.path.join(folders,f'image_{count}.jpg')

        with open(file_path,'wb')as f:
            f.write(img_response.content)

    print(f'Downloaded: {full_url} to {file_path}')

print("Image downloading complete")


