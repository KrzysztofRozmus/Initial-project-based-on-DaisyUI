
from django import forms
from core.mixins import FormStyleMixin
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User

class RegisterForm(FormStyleMixin, UserCreationForm):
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


class LoginForm(FormStyleMixin, AuthenticationForm):
    username = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={
            "autofocus": True,
            "autocomplete": "email",
            "placeholder": "Enter your email",
        }),
    )