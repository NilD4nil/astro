from django.db import models
from django.contrib.auth.models import User

# Категория события
class Category(models.Model):
    name = models.CharField(max_length = 100)

 # Что показывается в админке
    def __str__(self):
        return self.name

# Астрономическое событие
class Event(models.Model):
    title = models.CharField(max_length = 200)
    description = models.TextField()
    date = models.DateTimeField()
    image_url = models.URLField(max_length = 500, blank = True)
    category = models.ForeignKey(Category, on_delete = models.CASCADE) # Связь с категорией через ..., чтобы 

    def __str__(self):
        return self.title

# Новость астрономии
class News(models.Model):
    title = models.CharField(max_length = 200)
    text = models.TextField()
    image_url = models.URLField(max_length = 500, blank = True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# Подписка пользователя на событие
class Subscription(models.Model):
    # Кто подписался 
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    # На какое событие
    event = models.ForeignKey(Event, on_delete = models.CASCADE)