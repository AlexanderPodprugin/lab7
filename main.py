import requests
import tkinter as tk
from PIL import Image, ImageTk
from io import BytesIO



# 1. Погода

API_KEY = "18c279f7bfc8b7a25a672c2b9f8848e1"   
city = "Moscow"

weather_url = "https://api.openweathermap.org/data/2.5/weather"
weather_params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric",
    "lang": "ru"
}

print("=" * 50)
print("ПОГОДА")
print("=" * 50)

weather_response = requests.get(weather_url, params=weather_params)

if weather_response.status_code == 200:
    weather_data = weather_response.json()

    print("Город:", weather_data["name"])
    print("Описание:", weather_data["weather"][0]["description"])
    print("Температура:", weather_data["main"]["temp"], "°C")
    print("Влажность:", weather_data["main"]["humidity"], "%")
    print("Давление:", weather_data["main"]["pressure"], "гПа")
    print("Скорость ветра:", weather_data["wind"]["speed"], "м/с")
else:
    print("Ошибка получения погоды")

# 2. Вакансии

print("\n" + "=" * 50)
print("ВАКАНСИИ (HH.RU)")
print("=" * 50)

hh_url = "https://api.hh.ru/vacancies"
hh_params = {
    "text": "Python",
    "area": 1,
    "per_page": 3
}

hh_response = requests.get(hh_url, params=hh_params)

if hh_response.status_code == 200:
    hh_data = hh_response.json()

    for vacancy in hh_data["items"]:
        print("\nНазвание:", vacancy["name"])
        print("Компания:", vacancy["employer"]["name"])
        print("Город:", vacancy["area"]["name"])
        print("Опыт:", vacancy["experience"]["name"])
        print("Тип занятости:", vacancy["employment"]["name"])
        print("Дата публикации:", vacancy["published_at"])
else:
    print("Ошибка получения вакансий")

# 3. генератор картинок

def load_cat():
    try:
        url = "https://cataas.com/cat?timestamp=" + str(id(object()))
        response = requests.get(url)
        response.raise_for_status()

        img_data = response.content
        image = Image.open(BytesIO(img_data))
        image = image.resize((400, 400))

        photo = ImageTk.PhotoImage(image)

        label.config(image=photo)
        label.image = photo  # важно! иначе картинка пропадёт

    except Exception as e:
        print("Ошибка загрузки картинки:", e)

# Окно
root = tk.Tk()
root.title("Генератор котиков")

label = tk.Label(root)
label.pack()

button = tk.Button(root, text="Следующая картинка", command=load_cat)
button.pack(pady=10)

load_cat()

root.mainloop()