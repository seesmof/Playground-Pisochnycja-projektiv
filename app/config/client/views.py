from django.http import HttpRequest, JsonResponse
from django.shortcuts import render, redirect

from .models import Land
from .forms import CreateLandForm


def index(request: HttpRequest):
    return JsonResponse({"data": "Jesus is LORD"})


def read_lands(request: HttpRequest):
    lands = Land.objects.all()
    context = {
        "lands": lands,
    }
    return render(request, "client/read_lands.html", context)


def create_land(request: HttpRequest):
    form = CreateLandForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("read_lands")

    context = {"form": form}
    return render(request, "client/create_land.html", context)
