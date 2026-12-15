class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True


class Library:
    def __init__(self):
        self.books = [
            Book("The Hobbit", "J.R.R. Tolkien"),
            Book("Matilda", "Roald Dahl")
        ]

    def show_books(self):
        for book in self.books:
            if book.available:
                status = "Available"
            else:
                status = "Borrowed"

            print(book.title, "-", book.author, "-", status)

    def add_book(self, title, author):
        book = Book(title, author)
        self.books.append(book)
        print("Book added.")

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.available:
                    book.available = False
                    print("You borrowed", book.title)
                else:
                    print("This book is already borrowed.")
                return

        print("Book not found.")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if not book.available:
                    book.available = True
                    print("You returned", book.title)
                else:
                    print("This book was not borrowed.")
                return

        print("Book not found.")


library = Library()

while True:
    print("\nLibrary Menu")
    print("1. Show books")
    print("2. Add a book")
    print("3. Borrow a book")
    print("4. Return a book")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        library.show_books()

    elif choice == "2":
        title = input("Enter the book title: ")
        author = input("Enter the author's name: ")
        library.add_book(title, author)

    elif choice == "3":
        title = input("Enter the book title to borrow: ")
        library.borrow_book(title)

    elif choice == "4":
        title = input("Enter the book title to return: ")
        library.return_book(title)

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Please choose a number from 1 to 5.")