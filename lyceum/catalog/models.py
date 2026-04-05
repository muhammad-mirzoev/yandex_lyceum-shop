from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils.safestring import mark_safe
from sorl.thumbnail import get_thumbnail

from catalog.validators import validate_item_text
from core.models import PublishedModel

__all__ = [
    "Category",
    "Tag",
    "Item",
    "ItemMainImage",
    "ItemImage",
]


class Category(PublishedModel):
    slug = models.SlugField(
        verbose_name="слаг",
        max_length=200,
        unique=True,
        help_text="Только цифры, буквы латиницы и символы - и _",
    )
    weight = models.PositiveSmallIntegerField(
        verbose_name="вес",
        default=100,
        help_text="От 1 до 32767",
        validators=[
            MinValueValidator(1),
            MaxValueValidator(32767),
        ],
    )

    class Meta:
        verbose_name = "категория"
        verbose_name_plural = "категории"

    def __str__(self):
        return self.name


class Tag(PublishedModel):
    slug = models.SlugField(
        verbose_name="слаг",
        max_length=200,
        unique=True,
        help_text="Только цифры, буквы латиницы и символы - и _",
    )

    class Meta:
        verbose_name = "тег"
        verbose_name_plural = "теги"

    def __str__(self):
        return self.name


class Item(PublishedModel):
    text = models.TextField(
        verbose_name="текст",
        validators=[validate_item_text],
        help_text=(
            "Описание должно быть больше, чем из 2х слов и "
            'содержать слова "превосходно" или "роскошно"'
        ),
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="категория",
        help_text="Категория товара",
    )
    tags = models.ManyToManyField(
        Tag,
        related_name="items",
        verbose_name="теги",
        blank=True,
        help_text="Теги товара",
    )
    is_on_main = models.BooleanField(
        "на главной",
        default=False,
        help_text="Показывать товар на главной странице",
    )

    def get_image_300x300(self):
        if hasattr(self, "main_image") and self.main_image.image:
            thumb = get_thumbnail(
                self.main_image.image,
                "300x300",
                crop="center",
                quality=60,
            )
            return thumb.url
        return None

    def image_preview(self):
        if hasattr(self, "main_image") and self.main_image.image:
            thumb = get_thumbnail(
                self.main_image.image,
                "100x100",
                crop="center",
                quality=60,
            )
            return mark_safe(f'<img src="{thumb.url}" width="50" height="50">')
        return "—"

    class Meta:
        verbose_name = "товар"
        verbose_name_plural = "товары"

    def __str__(self):
        return self.name


class ItemMainImage(models.Model):
    item = models.OneToOneField(
        Item,
        on_delete=models.CASCADE,
        related_name="main_image",
        verbose_name="товар",
        help_text="Товар, которому принадлежит главное изображение",
    )
    image = models.ImageField(
        "главное изображение",
        upload_to="catalog/main_images/",
        help_text="Главное изображение товара",
    )

    class Meta:
        verbose_name = "главное изображение"
        verbose_name_plural = "главные изображения"

    def __str__(self):
        return f"Главное изображение: {self.item.name}"


class ItemImage(models.Model):
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="товар",
        help_text="Товар, которому принадлежит изображение галереи",
    )
    image = models.ImageField(
        "изображение",
        upload_to="catalog/images/",
        help_text="Изображение товара",
    )

    class Meta:
        verbose_name = "изображение"
        verbose_name_plural = "изображения"

    def __str__(self):
        return f"Изображение: {self.item.name}"
