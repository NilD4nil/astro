# Звёздный календарь

Веб-платформа астрономических событий: каталог событий, лента новостей и подписки пользователей

# Стек
backend: Python, Django, Django REST Framework
frontend: HTML, CSS, JavaScript (fetch)
БД: SQLite
Тесты: Django TestCase

# Структура
'backend/' - сервер и API
'frontend/' - страницы сайта

# Запуск backend
cd backend
python -m venv venv
venv\Scripts\activate
pip install django djangorestframework django-cors-headers
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

# Запуск frontend
Открыть 'frontend/index.html' через расширение Live Server в VS Code

# Тесты
cd backend
python manage.py test

# Страницы
События, Страница события, Новости, Мои подписки, Вход (и Выход), Регистрация

# Таблицы БД
Category, Event, News, Subscription (и встроенная User)