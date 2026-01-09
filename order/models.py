from django.db import models
from client.models import Client
from seller.models import Product
from delivery.models import Delivery

# Create your models here.

class Kargo(models.Model): 
    name = models.CharField(max_length=255)
    kargo_id = models.models.BigAutoField(primary_key=True)
    kargo_status = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.name} - {self.kargo_status}"


from django.db import models

class Order(models.Model):
    class OrderStatus(models.TextChoices):
        ORDER_CREATED = "Buyurtma yaratildi"
        ORDER_CONFIRMING = "Buyurtma tasdiqlanyapti"
        SUPPLIER_PREPARING_ORDER = "Yetkazib beruvchi buyurtmani tayyorlamoqda"
        SUPPLIER_DELIVERED_ORDER_CARGO = "Yetkazib beruvchi buyurtmani Kargoga yetkazib berdi"
        ORDER_IN_CARGO = "Buyurtma Kargo punktida"
        DELIVERING_TO_REGION = "Buyurtma Viloyatga yetkazilmoqda"
        DELIVERED_CARGO_REGION = "Buyurtma Kargosiga yetkazildi"
        DELIVERING_TO_CUSTOMER = "Buyurtma Mijozga yetkazilmoqda"
        DELIVERMAN_CANNOT_CONNECT = "Buyurtma Kurieri mijoz bilan boglana olmayapti ..."

    class PaymentType(models.TextChoices):
        CASH = "cash", "naqd pul"
        CART = "cart", "karta"
        CASH_CART = "cash/cart", "naqd/karta"
        MERCHANT = "merchant", "sotuvchi"

    client = models.ForeignKey('Client', on_delete=models.CASCADE)
    delivery = models.ForeignKey('Delivery', on_delete=models.CASCADE)
    kargo = models.ForeignKey('Kargo', on_delete=models.CASCADE)
    address = models.CharField(max_length=255)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    order_status = models.CharField(
        max_length=255,
        choices=OrderStatus.choices,
        default=OrderStatus.ORDER_CREATED,
    )
    payment_type = models.CharField(
        max_length=20,
        choices=PaymentType.choices,
        default=PaymentType.CASH,
    )
    is_send_kargo = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.client} - {self.order_status} - {self.total_price}"


class OrderProducts(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.order} - {self.product_id}"
    


class OrderCancelled(models.Model): 
        class CancelledStatus(models.TextChoices):
            CLIENT_CANCELLED = "client_cancelled", "Mijoz bekor qildi"
            DELIVERY_CANCELLED = "delivery_cancelled", "Yetkazuvchi bekor qildi"
            SYSTEM_CANCELLED = "system_cancelled", "Tizim bekor qildi"
            OTHER = "other", "Boshqa sabab"

        order = models.ForeignKey(Order, on_delete=models.CASCADE)
        cancelled_status = models.CharField(
            max_length=50,
            choices=CancelledStatus.choices,
            blank=True,
            null=True,
        )
        comment = models.CharField(max_length=255)
    
        def __str__(self):
            return f"{self.order} - {self.cancelled_status}"
    


class Address(models.Model): 
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    in_tashkent = models.BooleanField(default=False)
    address_name = models.CharField(max_length=255)
    longitude = models.CharField(max_length=255, blank=True, null=True)
    langitude = models.CharField(max_length=255, blank=True, null=True)
    street = models.CharField(max_length=255)
    home = models.CharField(max_length=100)
    apartment = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.street}, {self.city}, {self.region}"
    
