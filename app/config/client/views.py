from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from .forms import BirthDateInputForm


# Create your views here.
def index(request: HttpRequest) -> HttpResponse:
    context = dict()
    context["form"] = BirthDateInputForm()
    return render(request, template_name="client/index.html", context=context)
