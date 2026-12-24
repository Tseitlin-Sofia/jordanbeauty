from django.test import TestCase
from rest_framework import status
from django.db import IntegrityError
from django.db.models.deletion import ProtectedError

from catalog.models import Book
from orders.models import Order, OrderItem


class OrderModelTestCase(TestCase):

    def test_create_order(self):
        email = "test@example.com"
        order = Order.objects.create(email=email)
        self.assertEqual(order.email, email)
        self.assertEqual(order.status, Order.Status.CREATED)

    def test_created_at_and_updated_at_fields(self):
        order = Order.objects.create(email="test@example.com")
        old_updated_at = order.updated_at
        self.assertIsNotNone(order.created_at)
        order.email = "updated@example.com"
        order.save()
        self.assertGreater(order.updated_at, old_updated_at)


class OrderItemModelTestCase(TestCase):

    def setUp(self):
        self.order = Order.objects.create(email="test@example.com")
        self.book = Book.objects.create(
            title="Test Book", price=10.00, description="Test Description"
        )

    def test_create_order_item(self):
        order_item = OrderItem.objects.create(
            order=self.order,
            book=self.book,
            price_at_purchase=self.book.price
        )
        self.assertEqual(order_item.order, self.order)
        self.assertEqual(order_item.book, self.book)
        self.assertEqual(order_item.price_at_purchase, self.book.price)

    def test_unique_book_per_order_constraint(self):
        OrderItem.objects.create(
            order=self.order,
            book=self.book,
            price_at_purchase=self.book.price
        )
        with self.assertRaises(IntegrityError):
            OrderItem.objects.create(
                order=self.order,
                book=self.book,
                price_at_purchase=self.book.price
            )

    def test_delete_order_cascades_to_order_items(self):
        order_item = OrderItem.objects.create(
            order=self.order,
            book=self.book,
            price_at_purchase=self.book.price
        )
        self.order.delete()
        self.assertFalse(OrderItem.objects.filter(pk=order_item.pk).exists())

    def test_delete_book_protects_order_items(self):
        OrderItem.objects.create(
            order=self.order,
            book=self.book,
            price_at_purchase=self.book.price
        )
        with self.assertRaises(ProtectedError):
            self.book.delete()