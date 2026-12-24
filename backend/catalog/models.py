from django.db import models

from config import constants


class Book(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=constants.MAX_TITLE_BOOK_LENGTH)
    price = models.DecimalField(
        max_digits=constants.MAX_BOOK_PRICE_DIGITS,
        decimal_places=constants.MAX_BOOK_PRICE_DECIMAL_PLACES
    )
    cover = models.ImageField(upload_to='book_covers/', null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    file = models.FileField(upload_to='book_files/', null=True, blank=True)
