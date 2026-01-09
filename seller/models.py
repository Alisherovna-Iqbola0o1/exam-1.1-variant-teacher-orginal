from django.db import models
from users.models import User
from seller.models import Product

# Create your models here.

class Seller(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    address = models.CharField(255)
    longitude = models.CharField(max_length=255, blank=True, null=True)
    langitude = models.CharField(max_length=255, blank=True, null=True)
    wallet = models.PositiveIntegerField(default=0)
    total_get_product_count = models.PositiveIntegerField(default=0)
    stock = models.PositiveIntegerField(default=0)

    def str(self):
        return f"{self.name} | {self.user.username}"
    

class SellerWallet(models.model):
    seller = models.ForeignKey(Seller, on_delete=models.SET_NULL, null=True)
    amount = models.IntegerField(default=0)
    is_take = models.BooleanField(default=False)

    def str(self):
        return f"{self.seller.name} | {self.amount}"


class Category(models.Model):
    parent = models.ForeignKey("self", on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    is_active = models.BooleanField(default=False)
    image = models.ImageField(upload_to="category/", blank=True, null=True)

    def str(self):
        return f"{self.name}"
    

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    seller = models.ForeignKey(Seller, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    stock_in_werehouse = models.IntegerField(default=0)
    selling_price = models.DecimalField(max_digits=10, decimal_places=0, default=0)
    input_price = models.DecimalField(max_digits=10, decimal_places=0, default=0)
    is_combo = models.BooleanField(default=False)

    def str(self):
        return self.name


class ComboProducts(models.Model):
    parent_combo = models.ForeignKey("user", on_delete=models.CASCADE)
    product = models.ManyToManyField(Product, blank=True)
    amount = models.SmallIntegerField(default=0)

    def str(self):
        return f"{self.product.name}"



class LeadStatus(models.Model):
    name = models.CharField(max_length=100)



class Client(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="clients")
    user_product_count = models.CharField(max_length=255)
    status = models.ForeignKey(LeadStatus, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)

    def str(self):
        return f"{self.user.username}"
    

class Favourite(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=0)
    price = models.IntegerField(default=0)

    def str(self):
        return f"{self.client} | {self.product}"