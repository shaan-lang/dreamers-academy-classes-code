import requests

from bs4 import BeautifulSoup

import pandas as pd


main_url = "https://quotes.toscrape.com/page/"

headers = {"User-Agent":"Mozilla/5.0"}


for i in range(1,11):
    url = f"{main_url}{i}/"
    response = requests.get(url,headers=headers)
    soup = BeautifulSoup(response.text,"html.parser")
    quotes = soup.find_all('span',class_ = 'text')
    for quote in quotes:
        print(quote.get_text())

    author = soup.find_all('small',class_ ='author')
    for writer in author:
        print(writer.get_text())
        
    
    print(f"Page {i} scrapped successfully")
    print(f'-'*100)
