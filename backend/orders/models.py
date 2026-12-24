from django.db import models

from config import constants
from catalog.models import Book


class Order(models.Model):

    class Status(models.TextChoices):
        CREATED = "created", "Создан"
        PAID = "paid", "Оплачен"
        CANCELLED = "cancelled", "Отменён"

    id = models.AutoField(primary_key=True)
    status = models.CharField(
        max_length=constants.MAX_ORDER_STATUS_LENGTH,
        choices=Status.choices,
        default=Status.CREATED
    )
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Order {self.id} - {self.status}"


class OrderItem(models.Model):
    id = models.AutoField(primary_key=True)
    order = models.ForeignKey(
        Order, related_name='items', on_delete=models.CASCADE
    )
    book = models.ForeignKey(
        Book, related_name='order_items', on_delete=models.PROTECT
    )
    price_at_purchase = models.DecimalField(
        max_digits=constants.MAX_BOOK_PRICE_DIGITS,
        decimal_places=constants.MAX_BOOK_PRICE_DECIMAL_PLACES
    )

    def __str__(self):
        return f"Order {self.order.id} - Book {self.book.title}"

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["order", "book"],
                name="unique_book_per_order"
            )
        ]
