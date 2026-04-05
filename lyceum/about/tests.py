from http import HTTPStatus

from django.test import TestCase
from django.urls import reverse

__all__ = []


class AboutTests(TestCase):
    def test_about_page(self):
        response = self.client.get(reverse("about:about"))
        self.assertEqual(response.status_code, HTTPStatus.OK)
