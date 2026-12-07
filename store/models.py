
from django.db import models

class Product(models.Model):

    CATEGORY_CHOICES = [
        ('Smartphones', 'Smartphones'),
        ('Laptops', 'Laptops'),
        ('Headphones', 'Headphones'),
        ('Smart Watches', 'Smart Watches'),
    ]

    name = models.CharField(max_length=200)
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='Smartphones'
    )
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.URLField(blank=True)

    # New Product Features
    brand = models.CharField(max_length=100, blank=True)
    features = models.TextField(blank=True)
    specifications = models.TextField(blank=True)
    warranty = models.CharField(max_length=100, blank=True)
    stock = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name
