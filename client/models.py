from django.db import models
from users.models import User
from seller.models import Product


class Tags(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class LeadStatus(models.Model):
    name = models.CharField(max_length=100)
    status_id = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Client(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    orders_count = models.PositiveIntegerField(default=0)
    returns_products_count = models.PositiveIntegerField(default=0)

    tags = models.ManyToManyField(Tags, blank=True)
    lead_status = models.ForeignKey(LeadStatus, on_delete=models.CASCADE)

    trek_number = models.PositiveIntegerField()
    custom_number = models.PositiveIntegerField()
    from_where = models.CharField(max_length=255)

    favourites = models.ManyToManyField(
        Product,
        related_name='favourite_clients',
        blank=True
    )

    def __str__(self):
        return str(self.user)


class Cart(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=0, default=0)

    def __str__(self):
        return f"{self.client} - {self.product}"



