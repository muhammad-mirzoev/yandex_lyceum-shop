import re

from django.conf import settings

__all__ = []


class ReverseRussianMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.counter = 0

    CYRILLIC_WORD_RE = re.compile(r"\b[А-Яа-яЁё]+\b")

    def __call__(self, request):
        response = self.get_response(request)

        if not settings.ALLOW_REVERSE:
            return response

        self.counter += 1

        if self.counter % 10 != 0:
            return response

        if not hasattr(response, "content"):
            return response

        content = response.content.decode("utf-8")

        def reverse_word(match):
            return match.group(0)[::-1]

        content = self.CYRILLIC_WORD_RE.sub(reverse_word, content)

        response.content = content.encode("utf-8")
        return response
