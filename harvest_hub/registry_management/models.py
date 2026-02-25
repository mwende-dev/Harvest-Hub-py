from django.db import models
from django.contrib.auth.models import User

class Member(models.Model):
    CATEGORY_CHOICES = [
        ('farmer', 'Farmer'),
        ('porter', 'Porter'),
        ('clerk', 'Clerk'),
    ]

    STATUS_CHOICES = [
        ('active', 'Active'),
        ('dormant', 'Dormant'),
        ('closed', 'Closed'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='farmer')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')

    # General Information
    kra_pin = models.CharField(max_length=20, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    nationality = models.CharField(max_length=50, blank=True, null=True)
    route = models.CharField(max_length=100, blank=True, null=True)

    # Communication Details
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)
    address = models.TextField()
    postal_code = models.CharField(max_length=10, blank=True, null=True)

    # Bank Details
    bank_name = models.CharField(max_length=100, blank=True, null=True)
    bank_code = models.CharField(max_length=20, blank=True, null=True)
    account_number = models.CharField(max_length=20, blank=True, null=True)

    join_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name} - {self.category}'
