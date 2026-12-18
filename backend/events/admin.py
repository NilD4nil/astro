from django.contrib import admin
from .models import Category, Event, News, Subscription

admin.site.register(Category)
admin.site.register(Event)
admin.site.register(News)
admin.site.register(Subscription)