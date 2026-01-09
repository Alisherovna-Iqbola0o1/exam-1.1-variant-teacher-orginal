from django.db import models
from users.models import User

# Create your models here.

class Delivery(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    wallet = models.PositiveIntegerField(default=0)
    orders_count = models.IntegerField(default=0)
    working_status = models.BooleanField(default=True)

    def str(self):
        return f"{self.user.username}"
    

class DeliveryWalletLog(models.Model):
    class Type(models.TextChoices):
        CASH = "cash", "naqd pul"
        CART = "cart", "karta"
        BOTH = "both", "ikkalasi ham"

    delivery = models.ForeignKey(Delivery, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount_cash = models.PositiveIntegerField()
    amount_cart = models.PositiveIntegerField()
    type = models.CharField(
        max_length = 20,
        choices = Type.choices
    )

    def str(self):
        return f"{self.user.username}"
    

class DeliveryWorkdays(models.Model):
    delivery_id = models.ForeignKey(Delivery, on_delete=models.CASCADE)
    work_time = models.TimeField()    #time == TiField
    week_days = models.DateTimeField()

    def str(self):
        return f"{self.work_time} {self.week_days}"


class WeekDays(models.Model):
    name = models.ManyToManyField(DeliveryWorkdays, blank=True)

    def str(self):
        return f"{self.name}"
    

class DeliveryAddresses(models.Model):
    delivery = models.ForeignKey(Delivery, on_delete=models.CASCADE)
    address_name = models.CharField(max_length=255)
    longitude = models.CharField(max_length=255, blank=True, null=True)
    langitude = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def str(self):
        return f"{self.address_name}"
    

class DeliveryGroup(models.Model):
    delivery = models.ForeignKey(Delivery, on_delete=models.CASCADE)
    group_name = models.CharField(max_length=100)
    group_id = models.PositiveIntegerField()

    def str(self):
        return f"{self.group_name}"
    

class DeliveryGroupTopic(models.Model):
    delivery_group = models.ForeignKey(DeliveryGroup, on_delete=models.CASCADE)
    topic_name = models.CharField(max_length=255)
    message_id = models.PositiveIntegerField()
    topic_id = models.PositiveIntegerField()
    
    def str(self):
        return f"{self.topic_name}"