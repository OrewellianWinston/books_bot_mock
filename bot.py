import json
import os


FILE_NAME = "books.json"


class BookStorage:
    def __init__(self, file_name):
        self.file_name = file_name
        self.books = []
        self.load()

    def load(self):
        if not os.path.exists(self.file_name):
            self.books = []
            return

        try:
            with open(self.file_name, encoding="utf-8") as f:
                self.books = json.load(f)
        except json.JSONDecodeError:
            self.books = []

    def save(self):
        with open(self.file_name, "w", encoding="utf-8") as f:
            json.dump(self.books, f, ensure_ascii=False, indent=2)

    def add(self, title, author):
        item = {
            "id": self.next_id(),
            "title": title,
            "author": author,
            "read": False,
        }
        self.books.append(item)
        self.save()

    def next_id(self):
        biggest = 0
        for book in self.books:
            if book["id"] > biggest:
                biggest = book["id"]
        return biggest + 1

    def mark_read(self, book_id):
        for book in self.books:
            if book["id"] == book_id:
                book["read"] = True
                self.save()
                return True
        return False

    def all(self):
        return self.books


def print_books(storage):
    books = storage.all()
    if len(books) == 0:
        print("Список пустой")
        return

    for book in books:
        status = "прочитал"
        if not book["read"]:
            status = "хочу прочитать"
        print(f"{book['id']}. {book['title']} — {book['author']} ({status})")


def find_books(storage):
    query = input("Что искать: ").strip().lower()
    found = []

    for book in storage.all():
        title = book["title"].lower()
        author = book["author"].lower()
        if query in title or query in author:
            found.append(book)

    if len(found) == 0:
        print("Ничего нет")
        return

    for book in found:
        print(f"{book['id']}. {book['title']} — {book['author']}")


def main():
    storage = BookStorage(FILE_NAME)

    while True:
        print()
        print("1 - добавить книгу")
        print("2 - показать список")
        print("3 - отметить прочитанной")
        print("4 - поиск")
        print("0 - выход")

        command = input("> ").strip()

        if command == "1":
            title = input("Название: ").strip()
            author = input("Автор: ").strip()
            if title != "":
                storage.add(title, author)
                print("Добавлено")
        elif command == "2":
            print_books(storage)
        elif command == "3":
            number = input("id книги: ").strip()
            try:
                ok = storage.mark_read(int(number))
                if ok:
                    print("Готово")
                else:
                    print("Не нашел")
            except ValueError:
                print("Нужен номер")
        elif command == "4":
            find_books(storage)
        elif command == "0":
            break
        else:
            print("Нет такой команды")


if __name__ == "__main__":
    main()
