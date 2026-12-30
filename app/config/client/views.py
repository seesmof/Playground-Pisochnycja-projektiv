from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect

from .forms import BirthDateInputForm


# Create your views here.
def index(request: HttpRequest) -> HttpResponse:
    if request.POST:
        form = BirthDateInputForm(request.POST)
        if form.is_valid():
            clean_data = form.cleaned_data
            birth_date = clean_data["birth_date"]
            print(birth_date)
            return redirect("results")
    else:
        form = BirthDateInputForm()
    return render(request, template_name="client/index.html", context={"form": form})


def result(request: HttpRequest) -> HttpResponse:
    return render(request, template_name="client/result.html", context={"age": 0})
