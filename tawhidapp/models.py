from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class UserModel(AbstractUser):
    User_Type = [
        ('Admin', 'Admin'),
        ('User', 'User')
    ]

    user_type = models.CharField(max_length=10, choices=User_Type, default='User')
    nid = models.IntegerField( null=True, blank=True)
    phone = models.IntegerField( null=True, blank=True)

    def __str__(self):
        return self.username
    
class ProductModel(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    quantity = models.IntegerField()
    total = models.IntegerField()
    date = models.DateField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return self.name
    

class SellHistoryModel(models.Model):
    item_name = models.CharField(max_length=100)
    perday_sell = models.IntegerField()
    per_month_sell = models.IntegerField()
    date = models.DateField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return self.item_name