from http import HTTPStatus

from django.http import HttpResponse
from django.shortcuts import render

from catalog.models import Item

__all__ = [
    "home",
    "coffee",
]


def home(request):
    items = (
        Item.objects.filter(
            is_published=True,
            is_on_main=True,
            category__is_published=True,
        )
        .select_related("category")
        .prefetch_related("tags")
        .only(
            "name",
            "text",
            "category__name",
        )
        .order_by("name")
    )
    return render(request, "homepage/main.html", {"items": items})


def coffee(request):
    return HttpResponse(
        "Я чайник",
        status=HTTPStatus.IM_A_TEAPOT,
        content_type="text/plain; charset=utf-8",
    )
