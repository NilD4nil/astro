from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Category, Event, News, Subscription
from .serializers import CategorySerializer, EventSerializer, NewsSerializer

# Список категорий
class CategoryList(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    pagination_class = None

# Список событий с фильтром по категории, вывод по 6 штук
class EventList(generics.ListAPIView):
    serializer_class = EventSerializer

    def get_queryset(self):
        events = Event.objects.all().order_by('date') # сортировка по дате
        category = self.request.GET.get('category')
        if category:
            events = events.filter(category=category)
        return events

#Одно событие по номеру: готовый класс RetrieveAPIView, номер берётся из адреса
class EventDetail(generics.RetrieveAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer

#Список новостей - новые первыми
class NewsList(generics.ListAPIView):
    queryset = News.objects.all().order_by('-created_at')
    serializer_class = NewsSerializer

# Одна новость по номеру
class NewsDetail(generics.RetrieveAPIView):
    queryset = News.objects.all()
    serializer_class = NewsSerializer

# Создание пользователя и выдача токена
class Register(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):  # POST-запрос
        username = request.data.get('username')
        password = request.data.get('password')
        if not username or not password:
            return Response({'error': 'Введите логин и пароль'}, status = 400)
        if User.objects.filter(username = username).exists():
            return Response({'error': 'Такой логин уже занят'}, status = 400)
        user = User.objects.create_user(username = username, password=password)
        token = Token.objects.create(user = user)
        return Response({'token': token.key}, status=201)

#Список подписок через Get и создание новой подписки через Post
class SubscriptionList(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        subs = Subscription.objects.filter(user = request.user)
        events = [s.event for s in subs]
        data = EventSerializer(events, many = True).data
        return Response(data)

    def post(self, request):
        event_id = request.data.get('event')
        event = get_object_or_404(Event, id = event_id)
        Subscription.objects.get_or_create(user = request.user, event = event)
        return Response({'status': 'subscribed'}, status = 201)

#Отмена подписки на событие
class SubscriptionDelete(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, event_id):
        Subscription.objects.filter(user = request.user, event_id = event_id).delete()
        return Response(status = 204)