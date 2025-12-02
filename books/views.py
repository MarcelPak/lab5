from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Book

class BookListView(ListView):
    model = Book
    template_name = "books/book_list.html"
    context_object_name = "books"

    # FILTROWANIE
    def get_queryset(self):
        queryset = super().get_queryset()
        author = self.request.GET.get("author")
        if author:
            queryset = queryset.filter(author__icontains=author)
        return queryset


class BookCreateView(CreateView):
    model = Book
    fields = ["title", "author", "publication_date"]
    template_name = "books/book_form.html"
    success_url = reverse_lazy("book_list")


class BookUpdateView(UpdateView):
    model = Book
    fields = ["title", "author", "publication_date"]
    template_name = "books/book_form.html"
    success_url = reverse_lazy("book_list")


class BookDeleteView(DeleteView):
    model = Book
    template_name = "books/book_confirm_delete.html"
    success_url = reverse_lazy("book_list")
# Create your views here.
