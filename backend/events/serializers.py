from rest_framework import serializers
from .models import Category, Event, News

# Превращает категорию из бд в json для фронтенда
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        # какую модель брать, какие поля отдавать
        model = Category
        fields = ['id', 'name']

# Превращает событие в json
class EventSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True) #название категории

    class Meta:
        model = Event
        fields = ['id', 'title', 'description', 'date', 'image_url','category', 'category_name']

# Новость в json
class NewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = News
        fields = ['id', 'title', 'text', 'image_url','created_at']