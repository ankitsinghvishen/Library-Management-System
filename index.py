class Book:
    def __init__(self, title, author, book_id):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.is_issued = False

    def display_info(self):
        print(f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Issued: {self.is_issued}")


class User:
    def __init__(self, name, user_id):
        self.name = name
        self.user_id = user_id
        self.borrowed_books = []

    def borrow_book(self, book):
        if not book.is_issued:
            book.is_issued = True
            self.borrowed_books.append(book)
            print(f"{self.name} borrowed {book.title}")
        else:
            print("Book already issued!")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.is_issued = False
            self.borrowed_books.remove(book)
            print(f"{self.name} returned {book.title}")
        else:
            print("This book was not borrowed by user")


class Library:
    def __init__(self):
        self.books = []
        self.users = []

    def add_book(self, book):
        self.books.append(book)

    def add_user(self, user):
        self.users.append(user)

    def show_books(self):
        for book in self.books:
            book.display_info()


# ---- Main Program ----
lib = Library()

# Add books
b1 = Book("Python Basics", "John Doe", 1)
b2 = Book("OOP Concepts", "Jane Smith", 2)

lib.add_book(b1)
lib.add_book(b2)

# Add user
u1 = User("Ankit", 101)
lib.add_user(u1)

# Actions
lib.show_books()

u1.borrow_book(b1)
lib.show_books()

u1.return_book(b1)
lib.show_books()