import requests

api_key = '6a626a919045a450de7dc2b0581262bf'

city_1 ='Sylhet'
city_2 = 'Dhaka'
city_3 = 'Chittagong'

api_url_for_city1 = f"https://api.openweathermap.org/data/2.5/weather?q={city_1}&appid={api_key}"
api_url_for_city2 = f'https://api.openweathermap.org/data/2.5/weather?q={city_2}&appid={api_key}'
api_url_for_city3 = f'https://api.openweathermap.org/data/2.5/weather?q={city_3}&appid={api_key}'

request1 = requests.get(api_url_for_city1)
request2 = requests.get(api_url_for_city2)
request3 = requests.get(api_url_for_city3)

data1 = request1.json()
data2 = request2.json()
data3 = request3.json()

list = [data1,data2,data3]

for i in list:
    print(f"{i}\n")


dhakatemp = data1['main']['temp']
dhakafeel = data1['main']['feels_like']
dhakamin = data1['main']['temp_min']
dhakamax = data1['main']['temp_max']
dhakahumidity = data1['main']['humidity']


sylhetfeel = data2['main']['feels_like']
sylhettemp = data2['main']['temp']
sylhetmin = data2['main']['temp_min']
sylhetmax = data2['main']['temp_max']
sylhethumidity = data2['main']['humidity']



ctgtemp = data3['main']['temp']
ctgfeel = data3['main']['feels_like']
ctgmin = data3['main']['temp_min']
ctgmax = data3['main']['temp_max']
ctghumidity = data3['main']['humidity']

print(f'{city_1}')
print('-'*100)

print(f'Temperature:{dhakatemp}')
print(f"Feels Like:{dhakafeel}")
print(f"Minimum Temperature:{dhakamin}")
print(f"Maximum Temperature:{dhakamax}")
print(f"Humidity:{dhakahumidity}")
print("-"*100)





print(f'{city_2}')
print('-'*100)

print(f'Temperature:{sylhettemp}')
print(f"Feels Like:{sylhetfeel}")
print(f"Minimum Temperature:{sylhetmin}")
print(f"Maximum Temperature:{sylhetmax}")
print(f"Humidity:{sylhethumidity}")
print("-"*100)




print(f'{city_3}')
print('-'*100)

print(f'Temperature:{ctgtemp}')
print(f"Feels Like:{ctgfeel}")
print(f"Minimum Temperature:{ctgmin}")
print(f"Maximum Temperature:{ctgmax}")
print(f"Humidity:{ctghumidity}")
print("-"*100)

