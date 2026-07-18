import requests

from bs4 import BeautifulSoup

from urllib.parse import urljoin

import selenium

import smtplib

from email.message import EmailMessage

import schedule

import time

import pandas as pd

from datetime import datetime



url = 'https://www.batabd.com/collections/formal-shoes/products/bata-men-castle-mens-dress-1?variant=53383646085488'


def scrap():
    headers = {"User-Agent":"Mozilla/5.0"}
    response = requests.get(url,headers=headers)

    today = datetime.now()
    stylilzed_date = today.strftime("%d-%m-%Y")
    if response.status_code == 200:
        soup = BeautifulSoup(response.text,'html.parser')
        product = soup.find('h1',class_='product-title')
        price = soup.find_all('span',class_='price')
        items = []
        items.append({'Product Name':product.get_text(),'Product Price':price[1].get_text()})
        df=pd.DataFrame(items)
        csv_file_name = f'product info {stylilzed_date}.csv'
        df.to_csv(csv_file_name,index=False,encoding="utf-8")

        if price[1].get_text(strip=True) != 'Tk 7,999.00':
            items.append({'Product Name':product.get_text(),'Product Price':price[1].get_text()})
            df=pd.DataFrame(items)
            df.to_csv(csv_file_name,index=False,encoding="utf-8")
            receiver = 'helloworldbroski@hotmail.com'
            sender = 'krishherosylhet@gmail.com'
            app_pass = 'mdcnvirvexhcjjlb'

            msg = EmailMessage()
            msg['Subject']='price change of the product'
            msg['From']=sender
            msg['To']=receiver
            msg.set_content(f"This is a message from the python automated price tracking system. Recently, your products price has volatiled. Currently, the product price is {price[1].get_text()}")
            server = smtplib.SMTP_SSL("smtp.gmail.com",465)
            server.login(sender,app_pass)
            server.send_message(msg)
            server.quit()

            print("your product price update has been emailed")


schedule.every().day.at('17:34').do(scrap)

while True:

    schedule.run_pending()
    time.sleep(1)







