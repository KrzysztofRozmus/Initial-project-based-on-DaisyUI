from django.contrib.auth import login, logout
from django.shortcuts import redirect
from django.urls import reverse
from django.views.decorators.http import require_http_methods, require_POST

from core.utils import redirect_response, render_form
from .forms import RegisterForm, LoginForm


@require_http_methods(["GET", "POST"])
def register_view(request):
    if request.user.is_authenticated:
        return redirect_response(request, reverse("home:home"))

    form = RegisterForm(
        request.POST if request.method == "POST" else None
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect_response(request, reverse("home:home"))

    return render_form(
        request,
        form,
        page_template="app_accounts/register.html",
        form_title="Register",
        submit_label="Create account",
    )


@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        return redirect_response(request, reverse("home:home"))

    form = LoginForm(request, data=request.POST if request.method == "POST" else None)

    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect_response(request, reverse("home:home"))

    return render_form(
        request,
        form,
        page_template="app_accounts/login.html",
        form_title="Login",
        submit_label="Log in",
    )


@require_POST
def logout_view(request):
    logout(request)
    return redirect("home:home")
