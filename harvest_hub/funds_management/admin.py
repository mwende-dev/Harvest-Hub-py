from django.contrib import admin
from .models import Fund, Contribution

@admin.register(Fund)
class FundAdmin(admin.ModelAdmin):
    list_display = ('name', 'total_amount')

@admin.register(Contribution)
class ContributionAdmin(admin.ModelAdmin):
    list_display = ('member', 'fund', 'amount', 'date')
