from django.contrib import admin
from .models import Kargo, Order, OrderProducts, OrderCancelled, Address

# Register your models here.

admin.site.register(Kargo)
admin.site.register(Order)
admin.site.register(OrderProducts)
admin.site.register(OrderCancelled)
admin.site.register(Address)

