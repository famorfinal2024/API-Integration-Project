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

    if not title or not actor:
        return Response(
            {"error": "Missing title or actor parameter"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        movie_res = requests.get(
            f"http://www.omdbapi.com/?t={title}&apikey=d7ba2e8b"
        )

        actor_res = requests.get(
            f"https://api.tvmaze.com/search/people?q={actor}"
        )
#       Check if both API calls were successful
        if movie_res.status_code != 200 or actor_res.status_code != 200:
            return Response(
                {"error": "External API failed"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        movie_data = movie_res.json()
        actor_data = actor_res.json()

        if movie_data.get("Response") == "False":
            return Response(
                {"error": "Movie not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if not actor_data:
            return Response(
                {"error": "Actor not found"},
                status=status.HTTP_404_NOT_FOUND
            )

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

    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )