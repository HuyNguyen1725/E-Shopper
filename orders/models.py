from django.db import models
from users.models import User


class History(models.Model):
    email = models.EmailField(unique=False)
    phone = models.IntegerField(max_length=10, null=True, blank=True)
    name = models.CharField(max_length=150)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    price = models.DecimalField(max_digits=12, decimal_places=2)
    