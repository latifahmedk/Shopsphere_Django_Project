from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    category_name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.category_name


class ProductsModel(models.Model):
    products_category = models.ForeignKey(Category, on_delete=models.CASCADE)
    products_name = models.CharField(max_length=100)
    products_desc = models.CharField(max_length=200)
    products_price = models.IntegerField()
    products_image = models.ImageField(upload_to='uploads', default='Default.jpg')
    trending = models.BooleanField(default=False)
    offer = models.BooleanField(default=False)

    def __str__(self):
        return self.products_name


class CartModel(models.Model):
    # Allow null for old rows (fixes your migration error)
    product = models.ForeignKey(ProductsModel, on_delete=models.CASCADE, null=True, blank=True)

    quantity = models.IntegerField(default=1)
    host = models.ForeignKey(User, on_delete=models.CASCADE)

    @property
    def totalprice(self):
        if self.product:
            return self.product.products_price * self.quantity
        return 0   # safe fallback if any old null rows exist
