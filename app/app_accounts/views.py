from django.contrib.auth import login
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views.decorators.http import require_http_methods

from .forms import RegisterForm, LoginForm


def home_response(is_htmx):
    if is_htmx:
        response = HttpResponse(status=204)
        response["HX-Redirect"] = reverse("home:home")
        return response

    return redirect("home:home")


def render_auth_form(request, form, is_htmx, title, submit_label, page_template):
    context = {"form": form}

    if is_htmx:
        context.update({
            "form_title": title,
            "submit_label": submit_label,
            "form_action": request.path,
        })

        template = "forms/form_snippet.html"
    else:
        template = page_template

    return render(request, template, context)


@require_http_methods(["GET", "POST"])
def register_view(request):
    is_htmx = request.headers.get("HX-Request") == "true"

    if request.user.is_authenticated:
        return home_response(is_htmx)

    form = RegisterForm(
        request.POST if request.method == "POST" else None
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        return home_response(is_htmx)

    return render_auth_form(
        request=request,
        form=form,
        is_htmx=is_htmx,
        title="Rejestracja",
        submit_label="Zarejestruj się",
        page_template="app_accounts/register.html",
    )


@require_http_methods(["GET", "POST"])
def login_view(request):
    is_htmx = request.headers.get("HX-Request") == "true"

    if request.user.is_authenticated:
        return home_response(is_htmx)

    form = LoginForm(
        request,
        data=request.POST if request.method == "POST" else None
    )

    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return home_response(is_htmx)

    return render_auth_form(
        request=request,
        form=form,
        is_htmx=is_htmx,
        title="Logowanie",
        submit_label="Zaloguj się",
        page_template="app_accounts/login.html",
    )

# @require_http_methods(["GET", "POST"])
# def register_view(request):
#     if request.user.is_authenticated:
#         return redirect("home:home")
#
#     form = RegisterForm(request.POST or None)
#     if request.method == "POST" and form.is_valid():
#         form.save()
#         return redirect("home:home")
#
#     return render(request, "app_accounts/register.html", {"form": form})


# @require_http_methods(["GET", "POST"])
# def login_view(request):
#     if request.user.is_authenticated:
#         return redirect("home:home")
#
#     form = LoginForm(request, data=request.POST or None)
#     if request.method == "POST" and form.is_valid():
#         login(request, form.get_user())
#         return redirect("home:home")
#
#     return render(request, "app_accounts/login.html", {"form": form})
