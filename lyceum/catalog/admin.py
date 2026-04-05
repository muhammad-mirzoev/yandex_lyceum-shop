from django.contrib import admin

from catalog.models import Category, Item, ItemImage, ItemMainImage, Tag

__all__ = (
    "CatalogCategoryAdmin",
    "CatalogItemAdmin",
    "CatalogTagAdmin",
)


class ItemMainImageInline(admin.StackedInline):
    model = ItemMainImage
    extra = 0
    max_num = 1


class ItemImageInline(admin.TabularInline):
    model = ItemImage
    extra = 1


@admin.register(Category)
class CatalogCategoryAdmin(admin.ModelAdmin):
    list_display = (
        Category.name.field.name,
        Category.is_published.field.name,
    )


@admin.register(Tag)
class CatalogTagAdmin(admin.ModelAdmin):
    list_display = (
        Tag.name.field.name,
        Tag.is_published.field.name,
    )


@admin.register(Item)
class CatalogItemAdmin(admin.ModelAdmin):
    list_display = (
        Item.name.field.name,
        Item.is_published.field.name,
        "display_category",
        "image_preview",
    )

    list_editable = (Item.is_published.field.name,)
    list_display_links = (Item.name.field.name,)
    filter_horizontal = (Item.tags.field.name,)
    inlines = (ItemMainImageInline, ItemImageInline)

    @admin.display(description="категория")
    def display_category(self, obj):
        return obj.category
