from django.http import HttpRequest, JsonResponse
from django.shortcuts import render
from .models import Land


def index(request: HttpRequest):
    return JsonResponse({"data": "Jesus is LORD"})


def list_lands(request: HttpRequest):
    lands = Land.objects.all()
    context = {
        "lands": lands,
    }
    return render(request, "client/list_lands.html", context)
