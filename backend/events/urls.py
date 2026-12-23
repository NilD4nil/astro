from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from . import views

# Адреса api: с помощью path связываю адрес с классом из views
urlpatterns = [
    path('categories/', views.CategoryList.as_view()),
    path('events/', views.EventList.as_view()),
    path('events/<int:pk>/', views.EventDetail.as_view()),
    path('news/', views.NewsList.as_view()),
    path('news/<int:pk>/', views.NewsDetail.as_view()),
    path('register/', views.Register.as_view()),
    path('login/', obtain_auth_token),
    path('subscriptions/', views.SubscriptionList.as_view()),
    path('subscriptions/<int:event_id>/', views.SubscriptionDelete.as_view()),
]