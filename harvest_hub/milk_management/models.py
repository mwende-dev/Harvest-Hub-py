from django.db import models
from registry_management.models import Member

class MilkCollection(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)  # in liters
    quality = models.CharField(max_length=50)
    date = models.DateField(auto_now_add=True)
    price_per_liter = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f'{self.member} - {self.quantity}L - {self.date}'
