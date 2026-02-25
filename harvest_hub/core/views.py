from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db import models
from registry_management.models import Member
from financial_management.models import Transaction
from funds_management.models import Contribution

@login_required
def dashboard(request):
    total_members = Member.objects.count()
    total_transactions = Transaction.objects.count()
    total_funds = Contribution.objects.aggregate(total=models.Sum('amount'))['total'] or 0
    context = {
        'total_members': total_members,
        'total_transactions': total_transactions,
        'total_funds': total_funds,
    }
    return render(request, 'core/dashboard.html', context)
