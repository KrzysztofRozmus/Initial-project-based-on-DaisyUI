from django.contrib.auth.views import LoginView, LogoutView

from django.views.generic import CreateView
from django.urls import reverse_lazy

from .forms import LoginForm, RegisterForm

class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "app_accounts/register.html"
    success_url = reverse_lazy("home:home")


class UserLoginView(LoginView):
    template_name = "app_accounts/login.html"
    authentication_form = LoginForm