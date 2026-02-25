from django.contrib import admin
from .models import MilkCollection

@admin.register(MilkCollection)
class MilkCollectionAdmin(admin.ModelAdmin):
    list_display = ('member', 'quantity', 'quality', 'date', 'price_per_liter')
