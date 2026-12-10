"""Library Book Management System (console application)."""

books = {}  # book_id -> {"title": str, "author": str, "available": bool}


def add_book():
    book_id = input("Enter book ID: ").strip()
    if book_id in books:
        print("A book with this ID already exists.")
        return
    title = input("Enter title: ").strip()
    author = input("Enter author: ").strip()
    books[book_id] = {"title": title, "author": author, "available": True}
    print("Book added successfully.")


def search_book():
    book_id = input("Enter book ID to search: ").strip()
    book = books.get(book_id)
    if book is None:
        print("Book not found.")
        return
    status = "Available" if book["available"] else "Issued"
    print(f"ID: {book_id} | Title: {book['title']} | Author: {book['author']} | {status}")


def display_available():
    found = False
    print("\n--- Available Books ---")
    for book_id, book in books.items():
        if book["available"]:
            print(f"{book_id:<8} {book['title']:<30} {book['author']}")
            found = True
    if not found:
        print("No books available.")


def issue_book():
    book_id = input("Enter book ID to issue: ").strip()
    book = books.get(book_id)
    if book is None:
        print("Book not found.")
    elif not book["available"]:
        print("Book is already issued.")
    else:
        book["available"] = False
        print(f"'{book['title']}' issued successfully.")


def return_book():
    book_id = input("Enter book ID to return: ").strip()
    book = books.get(book_id)
    if book is None:
        print("Book not found.")
    elif book["available"]:
        print("This book was not issued.")
    else:
        book["available"] = True
        print(f"'{book['title']}' returned. Now available.")


def main():
    menu = {
        "1": ("Add Book", add_book),
        "2": ("Search Book by ID", search_book),
        "3": ("Display Available Books", display_available),
        "4": ("Issue Book", issue_book),
        "5": ("Return Book", return_book),
    }
    while True:
        print("\n===== Library Management System =====")
        for key, (label, _) in menu.items():
            print(f"{key}. {label}")
        print("6. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "6":
            print("Goodbye!")
            break
        action = menu.get(choice)
        if action:
            action[1]()
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()


# Search by title/author keyword feature
