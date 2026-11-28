
from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User

class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={
            "autocomplete": "email",
            "placeholder": "Enter your email",
        }),
    )

    class Meta:
        model = User
        fields = ("email",)


class LoginForm(AuthenticationForm):
    username = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={
            "autofocus": True,
            "autocomplete": "email",
            "placeholder": "Enter your email",
        }),
    )