from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("read_lands/", views.read_lands, name="read_lands"),
    path("create_land/", views.create_land, name="create_land"),
]
