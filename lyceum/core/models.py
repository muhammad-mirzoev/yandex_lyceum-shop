from django.db import models

__all__ = [
    "PublishedModel",
]


class PublishedModel(models.Model):
    name = models.CharField(
        verbose_name="название",
        max_length=150,
        unique=True,
        help_text="макс. 150 символов",
    )
    is_published = models.BooleanField(
        verbose_name="опубликовано",
        default=True,
        help_text="Опубликован ли объект",
    )

    class Meta:
        abstract = True
