from datetime import date
from dateutil.relativedelta import relativedelta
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
            return redirect("result", birth_date=birth_date)
    else:
        form = BirthDateInputForm()
    return render(request, template_name="client/index.html", context={"form": form})


def result(request: HttpRequest, birth_date: str) -> HttpResponse:
    birth_year, birth_month, birth_day = birth_date.split("-")
    birth_date_proper = date(int(birth_year), int(birth_month), int(birth_day))
    age = relativedelta(date.today(), birth_date_proper)
    formatted_age = f"{age.years} років, {age.months} місяців, {age.days} днів"
    return render(
        request, template_name="client/result.html", context={"age": formatted_age}
    )
