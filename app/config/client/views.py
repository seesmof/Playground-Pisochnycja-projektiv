from django.http import HttpRequest, JsonResponse
from django.shortcuts import render, redirect

from .models import Land
from .forms import CreateLandForm


def index(request: HttpRequest):
    return render(request, "client/index.html", {})


def create_land(request: HttpRequest):
    form = CreateLandForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("read_lands")

    context = {"form": form}
    return render(request, "client/create_land.html", context)


def read_lands(request: HttpRequest):
    lands = Land.objects.all()

    context = {
        "lands": lands,
    }
    return render(request, "client/read_lands.html", context)


def update_land(request: HttpRequest, id: int):
    land = Land.objects.get(pk=id)

    if request.method == "POST":
        form = CreateLandForm(request.POST, instance=land)
        if form.is_valid():
            form.save()
            return redirect("read_lands")
    else:
        form = CreateLandForm(instance=land)

    context = {"form": form, "land": land}
    return render(request, "client/update_land.html", context)


def delete_land(request: HttpRequest, id: int):
    land = Land.objects.get(pk=id)
    land.delete()
    return redirect("read_lands")
