from django.db import models

class Category(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Product(models.Model):

    name = models.CharField(max_length=200)

    price = models.IntegerField()

    old_price = models.IntegerField()

    image = models.URLField()

    rating = models.FloatField()

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    description = models.TextField()

    def __str__(self):
        return self.name
