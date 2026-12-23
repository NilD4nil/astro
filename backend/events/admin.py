from django.contrib import admin
from .models import Category, Event, News, Subscription

#Подключение моделей к админ-панели с помощью admin.site.register после этого в админке можно добавлять, менять и удалять записи этих таблиц
admin.site.register(Category)
admin.site.register(Event)
admin.site.register(News)
admin.site.register(Subscription)