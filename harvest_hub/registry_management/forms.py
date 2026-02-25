from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Member

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ['user', 'first_name', 'last_name', 'category', 'status', 'kra_pin', 'date_of_birth', 'nationality', 'route', 'phone', 'email', 'address', 'postal_code', 'bank_name', 'bank_code', 'account_number', 'is_active']

class FarmerRegistrationForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Member
        fields = ['first_name', 'last_name', 'category', 'kra_pin', 'date_of_birth', 'nationality', 'route', 'phone', 'email', 'address', 'postal_code', 'bank_name', 'bank_code', 'account_number']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')

        if password != password_confirm:
            raise forms.ValidationError("Passwords do not match")

        return cleaned_data

    def save(self, commit=True):
        # Create User first
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password'],
            first_name=self.cleaned_data['first_name'],
            last_name=self.cleaned_data['last_name']
        )

        # Create Member
        member = super().save(commit=False)
        member.user = user
        member.status = 'active'  # Automatically set to active
        member.is_active = True   # Automatically set to active
        if commit:
            member.save()
        return member