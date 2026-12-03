
import json
import os


class Book:
    def __init__(self, title, author, genre, total_pages):
        self.title = title
        self.author = author
        self.genre = genre
        self.total_pages = total_pages
        self.pages_read = 0
        self.completed = False
        self.reading_sessions = []

    def add_session(self, pages):
        remaining = self.total_pages - self.pages_read

        if pages <= 0 or pages > remaining:
            print(f"Enter pages between 1 and {remaining}.")
            return False

        self.pages_read += pages
        self.reading_sessions.append(pages)

        if self.pages_read == self.total_pages:
            self.completed = True

        return True

    def display(self):
        print("\n========== BOOK DETAILS ==========")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Genre: {self.genre}")
        print(f"Total pages: {self.total_pages}")
        print(f"Pages read: {self.pages_read}")
        print(f"Completed: {self.completed}")
        print(f"Reading sessions: {self.reading_sessions}")


def get_text(message):
    while True:
        value = input(message).strip()
        if value:
            return value
        print("This field cannot be empty.")


def get_number(message):
    while True:
        try:
            number = int(input(message))
            if number > 0:
                return number
            print("Enter a number greater than zero.")
        except ValueError:
            print("Please enter a valid number.")


def save_book(book):
    filename = "books.json"

    if os.path.exists(filename):
        with open(filename, "r") as file:
            try:
                books = json.load(file)
            except json.JSONDecodeError:
                books = []
    else:
        books = []

    books.append({
        "title": book.title,
        "author": book.author,
        "genre": book.genre,
        "total_pages": book.total_pages,
        "pages_read": book.pages_read,
        "completed": book.completed,
        "reading_sessions": book.reading_sessions
    })

    with open(filename, "w") as file:
        json.dump(books, file, indent=4)

    print("\nBook saved successfully!")


def main():
    print("===== BOOK READING MANAGEMENT SYSTEM =====")

    title = get_text("Enter book title: ")
    author = get_text("Enter author name: ")
    genre = get_text("Enter genre: ")
    total_pages = get_number("Enter total pages: ")

    book = Book(title, author, genre, total_pages)

    while book.pages_read < book.total_pages:
        remaining = book.total_pages - book.pages_read
        pages = get_number(
            f"Enter pages read (remaining {remaining}): "
        )

        if not book.add_session(pages):
            continue

        print(f"Progress: {book.pages_read}/{book.total_pages}")

        if book.completed:
            print("Congratulations! Book completed!")
            break

        choice = input("Add another session? (yes/no): ").lower()

        if choice != "yes":
            break

    book.display()
    save_book(book)


if __name__ == "__main__":
    main()
    value = 100
    print(value, type(value))

    value = "Harry Potter"
    print(value, type(value))
