from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from .models import Category, Event, News, Subscription


# Проверка модели, создание объекта в тестовой бд через testcase
class ModelTests(TestCase):
    def test_event_str(self):
        category = Category.objects.create(name='Затмения')
        event = Event.objects.create(
            title='Лунное затмение',
            description='Описание',
            date='2027-02-21T00:00:00Z',
            category=category,
        )
        self.assertEqual(str(event), 'Лунное затмение')


# Проверка api событий и новостей через apicliemt
class ApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.cat1 = Category.objects.create(name='Затмения')
        self.cat2 = Category.objects.create(name='Планеты')
        Event.objects.create(
            title='Событие 1', description='Описание',
            date='2027-01-01T00:00:00Z', category=self.cat1,
        )
        Event.objects.create(
            title='Событие 2', description='Описание',
            date='2027-02-01T00:00:00Z', category=self.cat2,
        )

    def test_event_list(self):
        response = self.client.get('/api/events/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['count'], 2)

    def test_event_filter_by_category(self):
        response = self.client.get('/api/events/?category=' + str(self.cat1.id))
        self.assertEqual(response.data['count'], 1)
        self.assertEqual(response.data['results'][0]['title'], 'Событие 1')

    def test_news_list(self):
        News.objects.create(title='Новость', text='Текст')
        response = self.client.get('/api/news/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['count'], 1)


# Проверка регистрации
class AuthTests(TestCase):
    def test_register(self):
        response = self.client.post(
            '/api/register/',
            {'username': 'test1', 'password': 'test12345'},
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 201)
        self.assertIn('token', response.data)
        self.assertTrue(User.objects.filter(username='test1').exists())


# Проверка подписок. Запросы отправляются от имени пользователя с токеном
class SubscriptionTests(TestCase):
    # Перед каждым тестом создается пользователь, токен, категория и событие
    def setUp(self):
        self.user = User.objects.create_user(username='test1', password='test12345')
        token = Token.objects.create(user=self.user)
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + token.key)
        category = Category.objects.create(name='Затмения')
        self.event = Event.objects.create(
            title='Событие', description='Описание',
            date='2027-01-01T00:00:00Z', category=category,
        )

    def test_subscribe(self):
        response = self.client.post('/api/subscriptions/', {'event': self.event.id}, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Subscription.objects.count(), 1)

    def test_unsubscribe(self):
        Subscription.objects.create(user=self.user, event=self.event)
        response = self.client.delete('/api/subscriptions/' + str(self.event.id) + '/')
        self.assertEqual(response.status_code, 204)
        self.assertEqual(Subscription.objects.count(), 0)

    def test_subscriptions_require_login(self):
        anonymous = APIClient()
        response = anonymous.get('/api/subscriptions/')
        self.assertEqual(response.status_code, 401)