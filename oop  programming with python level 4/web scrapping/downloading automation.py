from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import os
import time

folder = 'downloads'

os.makedirs(folder,exist_ok=True)
options = webdriver.ChromeOptions()

pref = {

    "download.default_directory":os.path.abspath(folder),
    "download.prompt_for_download":False,
    'download.directory_upgrade':True,
    'plugins.always_open_pdf_externally':True
}

options.add_experimental_option('prefs',pref)
driver=webdriver.Chrome(options=options)
