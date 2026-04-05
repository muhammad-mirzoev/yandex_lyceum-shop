from http import HTTPStatus

from django.test import TestCase
from django.urls import reverse

__all__ = []


class HomePageTests(TestCase):
    def test_homepage(self):
        response = self.client.get(reverse("homepage:home"))
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertContains(response, "Главная")


class CoffeeEndpointTests(TestCase):
    def test_coffee_status_and_content(self):
        response = self.client.get(reverse("homepage:coffee"))
        self.assertEqual(response.status_code, HTTPStatus.IM_A_TEAPOT)
        self.assertEqual(response.content.decode(), "Я чайник")
