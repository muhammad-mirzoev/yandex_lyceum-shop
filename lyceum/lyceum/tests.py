from django.http import HttpResponse
from django.test import override_settings, TestCase

from lyceum.middleware import ReverseRussianMiddleware

__all__ = []


class MockResponse(HttpResponse):
    def __init__(self, content=""):
        super().__init__(content=content.encode("utf-8"))


class ReverseRussianMiddlewareTests(TestCase):
    def setUp(self):
        ReverseRussianMiddleware.counter = 0
        self.middleware = ReverseRussianMiddleware(
            get_response=lambda r: MockResponse(
                "На Djangoджанго (лучшие) 24чайника чайника!",
            ),
        )

    @override_settings(ALLOW_REVERSE=True)
    def test_every_tenth_request_reverses_russian_words(self):
        for i in range(1, 21):
            response = self.middleware(None)
            content = response.content.decode("utf-8")

            if i % 10 == 0:
                self.assertIn("аН", content)
                self.assertIn("Djangoджанго", content)
                self.assertIn("еишчул", content)
                self.assertIn("24чайника", content)
                self.assertIn("акинйач", content)
            else:
                self.assertIn("На", content)
                self.assertIn("Djangoджанго", content)
                self.assertIn("лучшие", content)
                self.assertIn("24чайника", content)
                self.assertIn("чайника", content)

    @override_settings(ALLOW_REVERSE=False)
    def test_reverse_disabled(self):
        response = self.middleware(None)
        content = response.content.decode("utf-8")
        self.assertIn("На", content)
        self.assertIn("Djangoджанго", content)
        self.assertIn("лучшие", content)
