# API для Yatube

REST API для социальной сети [Yatube](https://github.com/yandex-praktikum/api-final-yatube-ad): сервис позволяет публиковать посты, объединять их в сообщества, комментировать записи и подписываться на любимых авторов.

## Описание

Проект решает задачу предоставления программного интерфейса к данным Yatube. Через API можно:

- получать список публикаций и отдельную публикацию по `id`, создавать, редактировать и удалять собственные посты;
- прикреплять к посту изображение и при необходимости указывать сообщество;
- получать комментарии к публикации, добавлять, изменять и удалять собственные комментарии;
- получать список сообществ и информацию о конкретном сообществе (создание и редактирование сообществ доступно только через админ-панель);
- подписываться на других пользователей, получать список своих подписок и искать подписки по `username` через параметр `search`;
- получать, обновлять и проверять JWT-токены.

Права доступа:

- анонимным пользователям доступно только чтение;
- исключение — эндпоинт `/api/v1/follow/`: он доступен только аутентифицированным пользователям;
- изменять и удалять можно только собственный контент, чужой контент доступен только для чтения.

Аутентификация — по JWT-токенам (Bearer). Добавление новых пользователей через API не предусмотрено: пользователи создаются через админ-панель.

## Установка

1. Клонируйте репозиторий и перейдите в него:

   ```bash
   git clone https://github.com/B1GM0NE3/api-final-yatube-ad.git
   cd api-final-yatube-ad
   ```

2. Создайте и активируйте виртуальное окружение:

   ```bash
   python3 -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate
   ```

3. Установите зависимости:

   ```bash
   pip install -r requirements.txt
   ```

4. Перейдите в директорию с `manage.py`, выполните миграции и создайте суперпользователя:

   ```bash
   cd yatube_api
   python manage.py migrate
   python manage.py createsuperuser
   ```

5. Запустите сервер разработки:

   ```bash
   python manage.py runserver
   ```

Документация API (ReDoc) доступна по адресу `http://127.0.0.1:8000/redoc/`, админ-панель — по адресу `http://127.0.0.1:8000/admin/`.

## Примеры запросов

Базовый адрес API: `http://127.0.0.1:8000/api/v1/`.

### Получение JWT-токена

```http
POST /api/v1/jwt/create/
Content-Type: application/json

{
  "username": "regular_user",
  "password": "iWannaBeAdmin"
}
```

Ответ:

```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

Дальше токен передаётся в заголовке: `Authorization: Bearer <access>`.

### Список публикаций

```http
GET /api/v1/posts/
```

```json
[
  {
    "id": 1,
    "author": "regular_user",
    "text": "Первая публикация",
    "pub_date": "2026-12-02T16:41:29.648Z",
    "image": null,
    "group": null
  }
]
```

При указании параметров `limit` и `offset` работает пагинация:

```http
GET /api/v1/posts/?limit=10&offset=0
```

### Создание публикации

```http
POST /api/v1/posts/
Authorization: Bearer <access>
Content-Type: application/json

{
  "text": "Текст новой публикации",
  "group": 1
}
```

### Комментарии к публикации

```http
GET /api/v1/posts/1/comments/
```

```http
POST /api/v1/posts/1/comments/
Authorization: Bearer <access>
Content-Type: application/json

{
  "text": "Отличный пост!"
}
```

### Сообщества

```http
GET /api/v1/groups/
GET /api/v1/groups/1/
```

### Подписки

```http
GET /api/v1/follow/
Authorization: Bearer <access>
```

```http
POST /api/v1/follow/
Authorization: Bearer <access>
Content-Type: application/json

{
  "following": "second_user"
}
```

Поиск по подпискам:

```http
GET /api/v1/follow/?search=second
Authorization: Bearer <access>
```

## Проверка API

В директории `postman_collection` лежит коллекция запросов для Postman. Перед запуском выполните `bash set_up_data.sh` (скрипт очищает базу и создаёт тестовых пользователей и группу), затем импортируйте файл `API_for_yatube.postman_collection.json` в Postman и запустите коллекцию.

## Технологии

- Python 3
- Django 3.2
- Django REST Framework 3.12
- djangorestframework-simplejwt — JWT-аутентификация
- django-filter — поиск по подпискам
- SQLite — база данных по умолчанию