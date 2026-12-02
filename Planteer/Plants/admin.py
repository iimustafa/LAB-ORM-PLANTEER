from django.contrib import admin
from .models import Country, Plant, Comment

# Register your models here.

@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "is_edible")
    list_filter = ("category", "is_edible", "countries")
    search_fields = ("name",)
    filter_horizontal = ("countries",)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("full_name", "plant", "created_at")
    search_fields = ("full_name", "content")
    list_filter = ("created_at",)
