from collections import defaultdict
from consts import book_abbreviation_to_book_number, book_number_to_name
import os
import json

current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "Bible", "bible.json")
with open(file_path, encoding="utf-8", mode="r") as f:
    data = json.load(f)

result = defaultdict(int)
for book_abbreviation in data.keys():
    book_number = book_abbreviation_to_book_number[book_abbreviation]
    for chapter_number in data[book_abbreviation]:
        print(book_number_to_name[book_number], chapter_number)
        for verse_number, verse_content in data[book_abbreviation][
            chapter_number
        ].items():
            result[str(book_number)][str(chapter_number)][
                str(verse_number)
            ] = verse_content

print(result)
