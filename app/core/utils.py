from django.http import HttpResponse
from django.shortcuts import redirect, render


def is_htmx(request):
    """It checks whether the request comes from HTMX."""
    return request.headers.get("HX-Request") == "true"


def render_form(request, form, *, page_template, **context):
    """It selects the appropriate template and submits the form data."""
    modal_mode = is_htmx(request)
    
    form_context = {
        "form": form,
        "form_action": request.path,
        "modal_mode": modal_mode,
        **context,
    }

    template = (
        "forms/form_snippet.html"
        if modal_mode
        else page_template
    )

    return render(request, template, form_context)


def redirect_response(request, url):
    """Redirects the user, taking HTMX into account."""
    if is_htmx(request):
        response = HttpResponse()
        response["HX-Redirect"] = url
        return response

    return redirect(url)
