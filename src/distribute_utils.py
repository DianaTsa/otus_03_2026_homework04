import json
import os
from typing import List, Dict
from csv_utils import load_books
from json_utils import load_users


def distribute_books(users: List[Dict], books: List[Dict]) -> List[Dict]:

    num_users = len(users)
    num_books = len(books)


    books_per_user = num_books // num_users
    remainder = num_books % num_users

    result_users = []
    for user in users:
        result_users.append({
            "name": user["name"],
            "gender": user["gender"],
            "address": user["address"],
            "age": user["age"],
            "books": []
        })


    book_index = 0
    for i in range(num_users):

        num_books_for_user = books_per_user + (1 if i < remainder else 0)


        for _ in range(num_books_for_user):
            if book_index < num_books:
                result_users[i]["books"].append(books[book_index])
                book_index += 1

    return result_users


def main():

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    books_path = os.path.join(base_dir, 'data', 'books.csv')
    users_path = os.path.join(base_dir, 'data', 'users.json')
    result_path = os.path.join(base_dir, 'result.json')

    # Загрузка данных
    print(f"Загрузка книг из: {books_path}")
    books = load_books(books_path)

    print(f"Загрузка пользователей из: {users_path}")
    users = load_users(users_path)

    # Распределение книг
    result = distribute_books(users, books)

    # Сохранение результата
    with open(result_path, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=4)

    print(f"Успешно распределено {len(books)} книг между {len(users)} пользователями")
    print(f"Результат сохранён в: {result_path}")


if __name__ == "__main__":
    main()