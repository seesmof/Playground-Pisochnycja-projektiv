from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from .consts import book_number_to_name, book_number_to_number_of_chapters


def index(request: HttpRequest) -> HttpResponse:
    books = [
        {"number": number, "name": name} for number, name in book_number_to_name.items()
    ]
    return render(request, template_name="client/index.html", context={"books": books})


def book(request: HttpRequest, book_number: int) -> HttpResponse:
    gotten_book = book_number_to_name[book_number]
    chapters_count = book_number_to_number_of_chapters[book_number]
    return render(
        request,
        template_name="client/book.html",
        context={
            "book_number": book_number,
            "book_name": gotten_book,
            "chapters_count": chapters_count,
            "chapters": list(chapter for chapter in list(range(1, chapters_count + 1))),
        },
    )


def chapter(
    request: HttpRequest, book_number: int, chapter_number: int
) -> HttpResponse:
    return render(
        request,
        template_name="client/chapter.html",
        context={
            "book_number": book_number,
            "book_name": book_number_to_name[book_number],
            "chapter_number": chapter_number,
        },
    )
