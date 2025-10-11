from django.db import models
from .Workspace import Workspace


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('fashion', '👗 Giyim & Aksesuar'),
        ('cosmetics', '💄 Kozmetik & Kişisel Bakım'),
        ('electronics', '📱 Elektronik & Teknoloji'),
        ('home_decor', '🛋️ Ev & Dekorasyon'),
        ('food_beverage', '🥘 Gıda & İçecek'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)