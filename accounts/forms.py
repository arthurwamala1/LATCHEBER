from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile


class StudentRegistrationForm(UserCreationForm):

    email = forms.EmailField()

    phone = forms.CharField(max_length=20)

    address = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3})
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]


class CompanyRegistrationForm(UserCreationForm):

    email = forms.EmailField()

    phone = forms.CharField(max_length=20)

    address = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3})
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]