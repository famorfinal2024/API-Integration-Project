import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema, OpenApiParameter

@extend_schema(
    tags=["Movie API"],
    parameters=[
        OpenApiParameter(name='title', type=str, required=True),
        OpenApiParameter(name='actor', type=str, required=True),
    ],
    responses={200: dict},
)

@api_view(['GET'])
def movie_actor(request, version = None):
    title = request.GET.get('title')
    actor = request.GET.get('actor')

   
        result = {
            "movie_title": movie_data.get("Title"),
            "year": movie_data.get("Year"),
            "genre": movie_data.get("Genre"),
            "actor_name": actor_data[0]["person"]["name"],
            "rating": movie_data.get("imdbRating"),
            "country": actor_data[0]["person"]["country"]["name"]
            if actor_data[0]["person"]["country"] else "Unknown"
        }

        return Response(result)
