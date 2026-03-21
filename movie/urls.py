from django.urls import path
from .views import movie_actor

urlpatterns = [
    path('movie-actor/', movie_actor, name='movie-actor'),
]