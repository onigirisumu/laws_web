from django.contrib import admin

from .models import Category, Document


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "document_number",
        "adoption_date",
        "status",
        "updated_at",
    )
    list_filter = ("category", "status", "adoption_date")
    search_fields = ("title", "description", "document_number", "authority")
    date_hierarchy = "adoption_date"
    ordering = ("-adoption_date", "title")
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        (
            "Основная информация",
            {
                "fields": (
                    "title",
                    "category",
                    "document_number",
                    "adoption_date",
                    "authority",
                    "status",
                )
            },
        ),
        ("Описание и источник", {"fields": ("description", "source_url", "file")}),
        ("Служебные поля", {"fields": ("created_at", "updated_at")}),
    )
