from django.contrib import admin
from .models import Warehouse, WarehouseGroup, WarehouseGroupTopic

# Register your models here.
admin.site.register(Warehouse)
admin.site.register(WarehouseGroup)
admin.site.register(WarehouseGroupTopic)

