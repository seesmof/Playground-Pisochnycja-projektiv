from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from .consts import book_number_to_name


def index(request: HttpRequest) -> HttpResponse: ...


def book(request: HttpRequest, book_number: int) -> HttpResponse: ...


def chapter(
    request: HttpRequest, book_number: int, chapter_number: int
) -> HttpResponse:
    print(book_number, chapter_number)
    return render(
        request,
        template_name="client/chapter.html",
        context={
            "book_name": book_number_to_name[book_number],
            "chapter_number": chapter_number,
        },
    )
