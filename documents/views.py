from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Category, Document


def home(request):
    context = {
        "documents_count": Document.objects.count(),
        "categories_count": Category.objects.count(),
        "active_count": Document.objects.filter(status=Document.STATUS_ACTIVE).count(),
        "recent_documents": Document.objects.select_related("category")[:5],
    }
    return render(request, "home.html", context)


def document_list(request):
    query = request.GET.get("q", "").strip()
    category_id = request.GET.get("category", "").strip()
    status = request.GET.get("status", "").strip()
    sort = request.GET.get("sort", "date_desc").strip()

    documents = Document.objects.select_related("category")

    if query:
        documents = documents.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(document_number__icontains=query)
            | Q(authority__icontains=query)
        )

    if category_id:
        documents = documents.filter(category_id=category_id)

    valid_statuses = {value for value, _label in Document.STATUS_CHOICES}
    if status in valid_statuses:
        documents = documents.filter(status=status)

    sort_options = {
        "date_desc": "-adoption_date",
        "date_asc": "adoption_date",
        "title": "title",
        "category": "category__name",
        "created": "-created_at",
    }
    documents = documents.order_by(sort_options.get(sort, "-adoption_date"), "title")

    paginator = Paginator(documents, 10)
    page_obj = paginator.get_page(request.GET.get("page"))

    params = request.GET.copy()
    params.pop("page", None)

    context = {
        "page_obj": page_obj,
        "documents": page_obj.object_list,
        "categories": Category.objects.all(),
        "status_choices": Document.STATUS_CHOICES,
        "query": query,
        "selected_category": category_id,
        "selected_status": status,
        "selected_sort": sort,
        "query_string": params.urlencode(),
        "total_found": paginator.count,
    }
    return render(request, "documents/document_list.html", context)


def document_detail(request, pk):
    document = get_object_or_404(Document.objects.select_related("category"), pk=pk)
    return render(request, "documents/document_detail.html", {"document": document})
