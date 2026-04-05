from http import HTTPStatus

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from catalog.models import Category, Item

__all__ = []


class CatalogTests(TestCase):
    def test_item_list(self):
        response = self.client.get(reverse("catalog:item_list"))
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_item_detail(self):
        response = self.client.get(reverse("catalog:item_detail", args=[1]))
        expected_statuses = (HTTPStatus.OK, HTTPStatus.NOT_FOUND)
        self.assertIn(response.status_code, expected_statuses)


class RePathTests(TestCase):
    def test_valid_numbers(self):
        valid_numbers = ["1", "123", "999999"]

        for number in valid_numbers:
            with self.subTest(number=number):
                response = self.client.get(
                    reverse("catalog:re_number", args=[number]),
                )
                self.assertEqual(response.status_code, HTTPStatus.OK)
                self.assertEqual(response.content.decode(), number)

    def test_invalid_numbers(self):
        invalid_numbers = ["0", "-1", "1.5", "abc", "12abc", ""]

        for number in invalid_numbers:
            with self.subTest(number=number):
                response = self.client.get(f"/catalog/re/{number}/")
                self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)


class ConverterTests(TestCase):
    def test_valid_converter_numbers(self):
        valid_numbers = ["1", "456", "999999"]

        for number in valid_numbers:
            with self.subTest(number=number):
                url = reverse("catalog:converter_number", args=[number])
                response = self.client.get(url)
                self.assertEqual(response.status_code, HTTPStatus.OK)
                self.assertEqual(response.content.decode(), number)

    def test_invalid_converter_numbers(self):
        invalid_numbers = ["0", "-5", "3.14", "abc", "123abc", ""]

        for number in invalid_numbers:
            with self.subTest(number=number):
                response = self.client.get(
                    f"/catalog/converter/{number}/",
                )
                self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)


class ItemModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Кофе",
            slug="coffee",
            weight=100,
            is_published=True,
        )

    def test_item_text_validator_positive(self):
        item = Item(
            name="Эспрессо",
            text="Этот напиток превосходно раскрывает вкус.",
            category=self.category,
            is_published=True,
        )
        try:
            item.full_clean()
        except ValidationError:
            self.fail("Валидатор выбросил ошибку при корректном тексте.")

    def test_item_text_validator_positive_with_second_word(self):
        item = Item(
            name="Латте",
            text="Роскошно сбалансированный напиток.",
            category=self.category,
            is_published=True,
        )
        try:
            item.full_clean()
        except ValidationError:
            self.fail("Валидатор выбросил ошибку при корректном тексте.")

    def test_item_text_validator_negative_message(self):
        item = Item(
            name="Американо",
            text="Просто обычный напиток.",
            category=self.category,
            is_published=True,
        )
        with self.assertRaises(ValidationError) as context:
            item.full_clean()
        self.assertIn("превосходно", str(context.exception))

    def test_category_slug_unique(self):
        Category.objects.create(
            name="Чай",
            slug="tea",
            weight=100,
            is_published=True,
        )
        category = Category(
            name="Другой чай",
            slug="tea",
            weight=200,
            is_published=True,
        )
        with self.assertRaises(ValidationError):
            category.full_clean()

    def test_validator_case_insensitive(self):
        item = Item(
            name="Капучино",
            text="РОСКОШНО приготовленный напиток.",
            category=self.category,
            is_published=True,
        )
        try:
            item.full_clean()
        except ValidationError:
            self.fail("Валидатор чувствителен к регистру.")

    def test_category_weight_min_valid(self):
        category = Category(
            name="Минимум",
            slug="min",
            weight=1,
            is_published=True,
        )
        try:
            category.full_clean()
        except ValidationError:
            self.fail("Минимальное допустимое значение weight вызвало ошибку.")

    def test_category_weight_max_valid(self):
        category = Category(
            name="Максимум",
            slug="max",
            weight=32767,
            is_published=True,
        )
        try:
            category.full_clean()
        except ValidationError:
            self.fail("Максимальное допустимое значение weight вызвало ошибку")


class ContextTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Кофе",
            slug="coffee-ctx",
            weight=100,
            is_published=True,
        )
        self.item = Item.objects.create(
            name="Эспрессо",
            text="Этот напиток превосходно раскрывает вкус.",
            category=self.category,
            is_published=True,
            is_on_main=True,
        )

    def test_homepage_context_has_items(self):
        response = self.client.get(reverse("homepage:home"))
        self.assertIn("items", response.context)

    def test_homepage_context_correct_type(self):
        response = self.client.get(reverse("homepage:home"))
        items = response.context["items"]
        self.assertEqual(len(items), 1)

    def test_homepage_only_on_main_items(self):
        Item.objects.create(
            name="Латте",
            text="Роскошно сбалансированный напиток.",
            category=self.category,
            is_published=True,
            is_on_main=False,
        )
        response = self.client.get(reverse("homepage:home"))
        items = response.context["items"]
        self.assertEqual(len(items), 1)

    def test_homepage_only_published_items(self):
        Item.objects.create(
            name="Латте",
            text="Роскошно сбалансированный напиток.",
            category=self.category,
            is_published=False,
            is_on_main=True,
        )
        response = self.client.get(reverse("homepage:home"))
        items = response.context["items"]
        self.assertEqual(len(items), 1)

    def test_item_list_context_has_items(self):
        response = self.client.get(reverse("catalog:item_list"))
        self.assertIn("items", response.context)

    def test_item_list_only_published(self):
        Item.objects.create(
            name="Латте",
            text="Роскошно сбалансированный напиток.",
            category=self.category,
            is_published=False,
        )
        response = self.client.get(reverse("catalog:item_list"))
        items = response.context["items"]
        for item in items:
            self.assertTrue(item.is_published)

    def test_item_detail_context_has_item(self):
        response = self.client.get(
            reverse("catalog:item_detail", args=[self.item.pk]),
        )
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertIn("item", response.context)

    def test_item_detail_404_for_unpublished(self):
        unpublished = Item.objects.create(
            name="Латте",
            text="Роскошно сбалансированный напиток.",
            category=self.category,
            is_published=False,
        )
        response = self.client.get(
            reverse("catalog:item_detail", args=[unpublished.pk]),
        )
        self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)
