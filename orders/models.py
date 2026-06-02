from django.db import models

class Order(models.Model):

    username = models.CharField(max_length=100)

    product_name = models.CharField(max_length=200)

    quantity = models.IntegerField()

    total_price = models.IntegerField()

    def __str__(self):
        return self.product_name