from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("result/<str:birth_date>", views.result, name="result"),
]
