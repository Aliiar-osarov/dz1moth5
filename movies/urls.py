from django.urls import path
from .views import MovieAPIView


urlpatterns = [
    path('movies/', MovieAPIView.as_view()),
]