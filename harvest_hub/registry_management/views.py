from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login
from .models import Member
from .forms import MemberForm, FarmerRegistrationForm

def farmer_registration(request):
    if request.method == 'POST':
        form = FarmerRegistrationForm(request.POST)
        if form.is_valid():
            member = form.save()
            login(request, member.user)
            messages.success(request, 'Registration successful! Welcome to Harvest Hub.')
            return redirect('core:dashboard')
    else:
        form = FarmerRegistrationForm()
    return render(request, 'registry_management/farmer_registration.html', {'form': form})

@login_required
def member_list(request):
    members = Member.objects.all()
    return render(request, 'registry_management/member_list.html', {'members': members})

@login_required
def member_detail(request, pk):
    member = get_object_or_404(Member, pk=pk)
    return render(request, 'registry_management/member_detail.html', {'member': member})

@login_required
def member_create(request):
    if request.method == 'POST':
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Member created successfully.')
            return redirect('registry_management:member_list')
    else:
        form = MemberForm()
    return render(request, 'registry_management/member_form.html', {'form': form})

@login_required
def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            messages.success(request, 'Member updated successfully.')
            return redirect('registry_management:member_list')
    else:
        form = MemberForm(instance=member)
    return render(request, 'registry_management/member_form.html', {'form': form})

@login_required
def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == 'POST':
        member.delete()
        messages.success(request, 'Member deleted successfully.')
        return redirect('registry_management:member_list')
    return render(request, 'registry_management/member_confirm_delete.html', {'member': member})
