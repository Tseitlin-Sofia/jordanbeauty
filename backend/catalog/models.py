from django.db import models

from . import constants


class Book(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=constants.MAX_TITLE_BOOK_LENGTH)
    price = models.DecimalField(
        max_digits=constants.MAX_BOOK_PRICE_DIGITS,
        decimal_places=constants.MAX_BOOK_PRICE_DECIMAL_PLACES
    )
    cover = models.ImageField(upload_to='book_covers/', null=True, blank=True)
    description = models.TextField(null=True, blank=True)


class Chapter(models.Model):
    id = models.AutoField(primary_key=True)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    title = models.CharField(max_length=constants.MAX_TITLE_CHAPTER_LENGTH)
    content = models.TextField()
    position = models.PositiveIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['book', 'position'],
                name='unique_chapter_position_per_book'
            )
        ]
        ordering = ['position']
