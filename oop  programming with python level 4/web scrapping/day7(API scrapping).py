import requests

API_key = '6a626a919045a450de7dc2b0581262bf'

city = 'Sylhet'

weather_url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_key}'

approval = requests.get(weather_url)

data = approval.json()

print(data)

temperature = data["main"]['temp']

humidity = data['main']['humidity']


print(f'{city} temperature:{temperature}\n{city} humidity:{humidity}')