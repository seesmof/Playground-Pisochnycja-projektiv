from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("list_lands/", views.list_lands, name="list_lands"),
]
