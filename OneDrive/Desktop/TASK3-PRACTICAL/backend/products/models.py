from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()

    price = models.FloatField()
    discount_price = models.FloatField(null=True, blank=True)

    category = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)

    stock = models.IntegerField(default=0)
    is_available = models.BooleanField(default=True)

    rating = models.FloatField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    # Optional image (for UI)
    image = models.URLField(blank=True, null=True)
    tags = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name