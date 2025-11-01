import requests
import json

url = "https://jsonplaceholder.typicode.com/posts"

    # Данные нового поста
post_data = {
    "userId": 1,
    "id": "339",
    "title": "Новый тестовый пост",
    "body": "Это тело созданного поста через API.",

    }


response = requests.post(url,data=json.dumps(post_data))
if response.status_code == 200:
    post = response.json()
    print(f"✅ Пост найден!")
    print(f"ID: {post['id']}")
    print(f"Пользователь: {post['userId']}")
    print(f"Заголовок: {post['title']}")
    print(f"Текст:\n{post['body'].replace('\\n', '\n')}")
elif response.status_code == 404:
    print("❌ Пост не найден (404).")
else:
    print(f"❌ Ошибка: HTTP {response.status_code}")
