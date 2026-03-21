from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status


class MovieActorTest(APITestCase):

    def test_movie_actor_api(self):
        url = reverse('movie-actor', kwargs={'version': 'v1'})

        response = self.client.get(url, {
            'title': 'Inception',
            'actor': 'Leonardo'
        })

        self.assertEqual(response.status_code, status.HTTP_200_OK)