

import requests
import json
# Задание 1. Получение данных из публичного API
url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

if response.status_code == 200:
    # Парсим JSON-ответ
    posts = response.json()

for i, post in enumerate(posts[-3:-1], start=1):
    print(post)
    # print(f"Заголовок: {post['title']}")
    # print(f"Тело: {post['body']}")

# Задание 2. Работа с параметрами запроса
