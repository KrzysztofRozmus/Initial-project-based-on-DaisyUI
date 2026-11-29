from django.contrib.auth import login
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .forms import RegisterForm, LoginForm


@require_http_methods(["GET", "POST"])
def register_view(request):
    if request.user.is_authenticated:
        return redirect("home:home")

    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("home:home")

    return render(request, "app_accounts/register.html", {"form": form})


@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        return redirect("home:home")

    form = LoginForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("home:home")

    return render(request, "app_accounts/login.html", {"form": form})

# class RegisterView(CreateView):
#     form_class = RegisterForm
#     template_name = "app_accounts/register.html"
#     success_url = reverse_lazy("home:home")
#
#
# class UserLoginView(LoginView):
#     template_name = "app_accounts/login.html"
#     authentication_form = LoginForm
