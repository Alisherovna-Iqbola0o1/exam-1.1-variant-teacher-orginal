from django.db import models

# Create your models here.

class Warehouse(models.Model):
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    longitude = models.CharField(max_length=255, blank=True, null=True)
    langitude = models.CharField(max_length=255, blank=True, null=True)
    total_products = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.name} - {self.address} - {self.total_products}"


class WarehouseGroup(models.Model):
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE)
    group_name = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.warehouse} - {self.group_name}"


class WarehouseGroupTopic(models.Model):
    warehouse_group = models.ForeignKey(WarehouseGroup, on_delete=models.CASCADE)
    topic_name = models.CharField(max_length=255)
    message_id = models.BigAutoField(primary_key=True)

    def __str__(self):
        return f"{self.warehouse_group} - {self.topic_name}"

