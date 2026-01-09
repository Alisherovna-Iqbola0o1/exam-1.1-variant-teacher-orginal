from django.contrib import admin
from .models import Seller, SellerWallet, Category, Product, ComboProducts, LeadStatus, Client, Favourite
# Register your models here.

admin.site.register(Seller)
admin.site.register(SellerWallet)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(ComboProducts)
admin.site.register(LeadStatus)
admin.site.register(Client)
admin.site.register(Favourite)

