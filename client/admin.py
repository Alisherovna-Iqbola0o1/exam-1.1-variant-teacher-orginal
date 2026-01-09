from django.contrib import admin
from .models import Tags, LeadStatus, Client, Cart

# Register your models here.

admin.site.register(Tags)
admin.site.register(LeadStatus)
admin.site.register(Client)
admin.site.register(Cart)
