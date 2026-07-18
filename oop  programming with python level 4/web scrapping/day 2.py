import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = 'https://en.wikipedia.org/wiki/Physics'

headers = {"User-Agent":"Mozilla/5.0"}

response = requests.get(url,headers=headers)

print(response.status_code)

soup = BeautifulSoup(response.text,'html.parser')

h1 = soup.find_all('h1')

p = soup.find_all('p')

links = soup.find_all('a')

for i in h1[:5]:
    print(i.text)
    

for i in p[:5]:
    print(i.text)

for i in links:
    href = i.get('href')
    text = i.get_text(strip = True)

    if href:
        url_join = urljoin(url,href)
        print(f'link-{url_join}, text-{text}')
    