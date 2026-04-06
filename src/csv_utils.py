import csv
from typing import List, Dict


def load_books(csv_file: str) -> List[Dict[str, str]]:

    books = []
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            book = {
                "title": row["Title"],
                "author": row["Author"],
                "pages": int(row["Pages"]),
                "genre": row["Genre"]
            }
            books.append(book)
    return books
