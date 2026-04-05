from django.urls import path, re_path, register_converter

from catalog.converters import PositiveIntConverter
from catalog.views import item_detail, item_list, number_view

app_name = "catalog"

register_converter(PositiveIntConverter, "posint")

urlpatterns = [
    path("", item_list, name="item_list"),
    path("<int:pk>/", item_detail, name="item_detail"),
    re_path(r"^re/(?P<number>0*[1-9]\d*)/$", number_view, name="re_number"),
    path("converter/<posint:number>/", number_view, name="converter_number"),
]
