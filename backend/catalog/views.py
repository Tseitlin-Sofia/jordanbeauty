from rest_framework import generics

from .models import Book
from .serializers import BookSerializer, BookDetailSerializer


class BookListView(generics.ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookDetailView(generics.RetrieveAPIView):
    queryset = Book.objects.only('id', 'title', 'price', 'cover')
    serializer_class = BookDetailSerializer
