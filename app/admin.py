from django.contrib import admin
from .models import ContactMessage, Product
# Register your models here.

class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "message", "created_at")

admin.site.register(ContactMessage, ContactAdmin)
admin.site.register(Product)

