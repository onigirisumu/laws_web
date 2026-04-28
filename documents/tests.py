from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Category, Document


class DocumentPagesTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Закон")
        self.document = Document.objects.create(
            title="Закон Республики Казахстан «О правовых актах»",
            category=self.category,
            document_number="№ 480-V ЗРК",
            adoption_date=date(2016, 4, 6),
            authority="Республика Казахстан",
            status=Document.STATUS_ACTIVE,
            description="Порядок разработки и применения правовых актов.",
            source_url="https://adilet.zan.kz/rus/docs/Z1600000480",
        )

    def test_home_page_available(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Электронный справочник")

    def test_document_list_search(self):
        response = self.client.get(reverse("documents:list"), {"q": "правовых"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.document.title)

    def test_document_list_category_filter(self):
        response = self.client.get(
            reverse("documents:list"),
            {"category": str(self.category.id), "status": Document.STATUS_ACTIVE},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.document.document_number)

    def test_document_detail_page_available(self):
        response = self.client.get(reverse("documents:detail", args=[self.document.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.document.source_url)
