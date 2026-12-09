from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("read_lands/", views.read_lands, name="read_lands"),
    path("create_land/", views.create_land, name="create_land"),
    path("update_land/<int:id>/", views.update_land, name="update_land"),
    path("delete_land/<int:id>/", views.delete_land, name="delete_land"),
]
