library = []


def add_book():

    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "status": "Available"
    }

    library.append(book)

    print("Book Added Successfully.")

def display_books():

    if len(library) == 0:
        print("No Books Available.")
        return

    for book in library:

        print("-------------------------")
        print("Book ID :", book["id"])
        print("Title   :", book["title"])
        print("Author  :", book["author"])
        print("Status  :", book["status"])

        if book["status"] == "Issued":
            print("Issued To :", book["student"])

def search_book():
    print("\nSearch book")
    print("1. search by Book ID")
    print("2. search by book title")
    print("3. search by book author")

    choice = input("Enter your choice: ")

    if choice == "1":
        book_id = input("Enter Book ID: " )

        for book in library:
            if book["id"] == book_id:
                print(book)
                return
    elif choice == "2":

        title = input("Enter the book title:")

        for book in library:
            if book["title"].lower() == title.lower():
                print(book)
                return
    elif choice == "3":

        author = input("Enter the book Author: ")
        for book in library:
            if book["author"].lower() == author.lower():
                print(book)
                return
    
    print("book not found.")

def update_book():

    book_id = input("Enter book ID: ")

    for book in library:

        if book["id"] == book_id:
            book["title"] = input("Enter new Title: ")
            book["author"] = input("Enter new author: ")

            print("book updated successfully.")
            return
    print("book not found.")

def delete_book():

    book_id = input("Enter Book ID: ")

    for book in library:

        if book["id"] == book_id:

            library.remove(book)

            print("Book Deleted Successfully.")
            return

    print("Book Not Found.")

def issued_books():

    found = False

    for book in library:

        if book["status"] == "Issued":

            print("-------------------------")
            print("Book ID :", book["id"])
            print("Title   :", book["title"])
            print("Author  :", book["author"])
            print("Issued To :", book["student"])

            found = True

    if found == False:
        print("No Issued Books.")

def return_book():

    book_id = input("Enter Book ID: ")

    for book in library:

        if book["id"] == book_id:

            if book["status"] == "Issued":

                book["status"] = "Available"

                del book["student"]

                print("Book Returned Successfully.")

            else:

                print("Book is already available.")

            return

    print("Book Not Found.")

def available_books():

    found = False

    for book in library:

        if book["status"] == "Available":

            print("-------------------------")
            print("Book ID :", book["id"])
            print("Title   :", book["title"])
            print("Author  :", book["author"])

            found = True

    if found == False:
        print("No Available Books.")

def issue_book():

    book_id = input("Enter Book ID: ")

    for book in library:

        if book["id"] == book_id:

            if book["status"] == "Available":

                student = input("Enter Student Name: ")

                book["student"] = student
                book["status"] = "Issued"

                print("Book Issued Successfully.")

            else:

                print("Book is already issued.")

            return

    print("Book Not Found.")


while True:

    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Issue Book")
    print("7. Return Book")
    print("8. Available Books")
    print("9. Issued Books")
    print("10. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        display_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        update_book()

    elif choice == "5":
        delete_book()

    elif choice =="6":
        issue_book()

    elif choice =="7":
        return_book()

    elif choice == "8":
        available_books()

    elif choice == "9":
        issued_books()
    

    elif choice == "10":
        print("Thank You")
        break

    