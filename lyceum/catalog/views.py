from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render

from catalog.models import Item

__all__ = [
    "item_list",
    "item_detail",
    "number_view",
]


def item_list(request):
    items = (
        Item.objects.filter(is_published=True, category__is_published=True)
        .select_related("category")
        .prefetch_related("tags")
        .only(
            "name",
            "text",
            "category__name",
        )
        .order_by("category__name")
    )
    return render(request, "catalog/item_list.html", {"items": items})


def item_detail(request, pk: int):
    item = get_object_or_404(
        Item.objects.filter(is_published=True)
        .select_related("category", "main_image")
        .prefetch_related("tags", "images"),
        pk=pk,
    )
    return render(request, "catalog/item.html", {"item": item})


def number_view(request, number):
    return HttpResponse(number)
