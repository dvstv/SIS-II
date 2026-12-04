from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookForm
from .models import Book


def _books():
    return Book.objects.select_related("author").prefetch_related("categories")


def book_list(request):
    return render(request, "books/book_list.html", {"books": _books()})


def book_detail(request, pk):
    book = get_object_or_404(_books(), pk=pk)
    return render(request, "books/book_detail.html", {"book": book})


@login_required
def book_create(request):
    form = BookForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        book = form.save()
        return redirect("book_detail", pk=book.pk)
    return render(request, "books/book_form.html", {"form": form, "title": "Добавить книгу"})


@login_required
def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, request.FILES or None, instance=book)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("book_detail", pk=book.pk)
    return render(request, "books/book_form.html", {"form": form, "title": "Редактировать книгу"})


@login_required
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        return redirect("book_list")
    return render(request, "books/book_confirm_delete.html", {"book": book})


# ---------- JSON API ----------

def _cover_url(book):
    return book.cover.url if book.cover else None


def api_book_list(request):
    data = [
        {
            "id": b.id,
            "title": b.title,
            "author": b.author.name,
            "categories": [c.name for c in b.categories.all()],
            "cover": _cover_url(b),
        }
        for b in _books()
    ]
    return JsonResponse(data, safe=False, json_dumps_params={"ensure_ascii": False})


def api_book_detail(request, pk):
    try:
        b = _books().get(pk=pk)
    except Book.DoesNotExist:
        return JsonResponse({"error": "Book not found"}, status=404)
    data = {
        "id": b.id,
        "title": b.title,
        "description": b.description,
        "author": b.author.name,
        "categories": [c.name for c in b.categories.all()],
        "cover": _cover_url(b),
        "created_at": b.created_at.isoformat(),
    }
    return JsonResponse(data, json_dumps_params={"ensure_ascii": False})
