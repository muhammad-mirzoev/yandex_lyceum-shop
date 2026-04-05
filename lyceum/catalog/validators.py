import re

from django.core.exceptions import ValidationError

__all__ = [
    "validate_item_text",
]


def validate_item_text(value):
    if not isinstance(value, str):
        raise ValidationError(
            "Некорректный формат текста.",
        )

    words = re.findall(r"\b\w+\b", value.lower())

    keywords = {"превосходно", "роскошно"}

    if not keywords.intersection(set(words)):
        raise ValidationError(
            'Текст должен содержать слово "превосходно" или "роскошно".',
        )
