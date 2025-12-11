from django.db import models

# Create your models here.

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "ContactMessage"

    def __str__(self):
        return self.name    

class Product(models.Model):
    name = models.CharField(max_length=100)
    desc = models.TextField()
    price = models.CharField(max_length=20)

    class Meta:
        db_table = "Product"

    def __str__(self):
        return self.name    



