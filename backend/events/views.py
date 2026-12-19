from rest_framework import generics
from .models import Category, Event, News
from .serializers import CategorySerializer, EventSerializer, NewsSerializer


class CategoryList(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    pagination_class = None


class EventList(generics.ListAPIView):
    serializer_class = EventSerializer

    def get_queryset(self):
        events = Event.objects.all().order_by('date')
        category = self.request.GET.get('category')
        if category:
            events = events.filter(category=category)
        return events


class EventDetail(generics.RetrieveAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer


class NewsList(generics.ListAPIView):
    queryset = News.objects.all().order_by('-created_at')
    serializer_class = NewsSerializer


class NewsDetail(generics.RetrieveAPIView):
    queryset = News.objects.all()
    serializer_class = NewsSerializer