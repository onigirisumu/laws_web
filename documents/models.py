from django.core.validators import FileExtensionValidator
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название категории")

    class Meta:
        ordering = ["name"]
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Document(models.Model):
    STATUS_ACTIVE = "active"
    STATUS_INACTIVE = "inactive"
    STATUS_DRAFT = "draft"
    STATUS_ARCHIVE = "archive"

    STATUS_CHOICES = [
        (STATUS_ACTIVE, "Действующий"),
        (STATUS_INACTIVE, "Утративший силу"),
        (STATUS_DRAFT, "Проект"),
        (STATUS_ARCHIVE, "Архивный"),
    ]

    title = models.CharField(max_length=500, verbose_name="Название документа")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    document_number = models.CharField(max_length=100, blank=True, verbose_name="Номер документа")
    adoption_date = models.DateField(verbose_name="Дата принятия")
    authority = models.CharField(max_length=255, blank=True, verbose_name="Орган принятия")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_ACTIVE,
        verbose_name="Статус",
    )
    description = models.TextField(blank=True, verbose_name="Краткое описание")
    source_url = models.URLField(blank=True, verbose_name="Ссылка на официальный источник")
    file = models.FileField(
        upload_to="documents/",
        blank=True,
        null=True,
        validators=[FileExtensionValidator(["pdf"])],
        verbose_name="PDF-файл",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата изменения")

    class Meta:
        ordering = ["-adoption_date", "title"]
        indexes = [
            models.Index(fields=["title"]),
            models.Index(fields=["status"]),
            models.Index(fields=["adoption_date"]),
        ]
        verbose_name = "Документ"
        verbose_name_plural = "Документы"

    def __str__(self):
        return self.title
