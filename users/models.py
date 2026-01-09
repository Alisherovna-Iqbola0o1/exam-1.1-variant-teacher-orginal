from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    class Role(models.TextChoices):
        SUPER_ADMIN = "s_admin", "Admin"
        ADMIN = "admin", "Admin"
        SELLER = "seller", "Sotuvchi"
        DELIVERY = "delivery", "Kurier"
        CLIENT = "client", "Mijoz"

    role = models.CharField(max_length=20, choices=Role.choices)
    address = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    telegram_id = models.CharField(max_length=20, blank=True, null=True)
    step = models.CharField(max_length=20, blank=True, null=True)
    language = models.CharField(max_length=10, default = "uz")

    def str(self):
        return f"{self.first_name} | {self.last_name}"