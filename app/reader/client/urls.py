from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("<int:book_number>", views.book, name="book"),
    path("<int:book_number>/<int:chapter_number>", views.chapter, name="chapter"),
]
