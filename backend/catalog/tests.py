from http import HTTPStatus
from decimal import Decimal

from django.urls import reverse
from rest_framework.test import APITestCase

from .models import Book


class BookAPITests(APITestCase):

    def test_book_list_returns_200(self):
        url = reverse("book-list")
        response = self.client.get(url)

        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_book_list_contains_book(self):
        book = Book.objects.create(
            title="Тестовая книга",
            price=Decimal("49.90"),
            description="Описание",
        )
        url = reverse("book-list")
        response = self.client.get(url)

        self.assertEqual(response.status_code, HTTPStatus.OK)

        book_ids = [book['id'] for book in response.data]
        self.assertIn(book.pk, book_ids)

    def test_book_detail_returns_200(self):
        book = Book.objects.create(
            title="Тестовая книга",
            price=Decimal("49.90"),
            description="Описание",
        )
        url = reverse("book-detail", args=[book.pk])
        response = self.client.get(url)

        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_book_detail_contains_correct_data(self):
        book = Book.objects.create(
            title="Тестовая книга",
            price=Decimal("49.90"),
            description="Описание",
        )
        url = reverse("book-detail", args=[book.pk])
        response = self.client.get(url)

        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertEqual(response.data['id'], book.pk)
        self.assertEqual(response.data['title'], book.title)
        self.assertEqual(Decimal(response.data['price']), book.price)

    def test_book_detail_returns_404_for_nonexistent_book(self):
        url = reverse("book-detail", args=[999])
        response = self.client.get(url)

        self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)

    def test_book_detail_not_contains_file(self):
        book = Book.objects.create(
            title="Тестовая книга",
            price=Decimal("49.90"),
            description="Описание",
            file="test_file.pdf"
        )
        url = reverse("book-detail", args=[book.pk])
        response = self.client.get(url)

        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertNotIn('file', response.data)

    def test_book_post_not_allowed(self):
        url = reverse("book-list")
        data = {
            "title": "Новая книга",
            "price": "29.90",
            "description": "Описание новой книги"
        }
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, HTTPStatus.METHOD_NOT_ALLOWED)

    def test_book_put_patch_delete_not_allowed(self):
        book = Book.objects.create(
            title="Тестовая книга",
            price=Decimal("49.90"),
            description="Описание",
        )
        url = reverse("book-detail", args=[book.pk])

        put_response = self.client.put(url, {"title": "Обновленная книга"})
        patch_response = self.client.patch(url, {"title": "Обновленная книга"})
        delete_response = self.client.delete(url)

        self.assertEqual(
            put_response.status_code, HTTPStatus.METHOD_NOT_ALLOWED
        )
        self.assertEqual(
            patch_response.status_code, HTTPStatus.METHOD_NOT_ALLOWED
        )
        self.assertEqual(
            delete_response.status_code, HTTPStatus.METHOD_NOT_ALLOWED
        )
