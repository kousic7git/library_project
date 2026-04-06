import json
import os

FILE_NAME = "library_data.json"

# -------------------- FILE HANDLING --------------------

def load_data():
    if not os.path.exists(FILE_NAME):
        return {"books": [], "issued": []}
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return {"books": [], "issued": []}

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

data = load_data()

# -------------------- FEATURES --------------------

def add_book():
    book_id = input("Enter Book ID: ")
    name = input("Enter Book Name: ")

    for book in data["books"]:
        if book["id"] == book_id:
            print("Book ID already exists!")
            return

    data["books"].append({"id": book_id, "name": name})
    save_data(data)
    print("✅ Book added successfully!")

def view_books():
    if not data["books"]:
        print("No books available.")
        return

    print("\n📚 Available Books:")
    for book in data["books"]:
        print(f"ID: {book['id']} | Name: {book['name']}")

def issue_book():
    book_id = input("Enter Book ID to issue: ")

    for book in data["books"]:
        if book["id"] == book_id:
            data["books"].remove(book)
            data["issued"].append(book)
            save_data(data)
            print("✅ Book issued successfully!")
            return

    print("❌ Book not found!")

def return_book():
    book_id = input("Enter Book ID to return: ")

    for book in data["issued"]:
        if book["id"] == book_id:
            data["issued"].remove(book)
            data["books"].append(book)
            save_data(data)
            print("✅ Book returned successfully!")
            return

    print("❌ Invalid Book ID!")

def search_book():
    name = input("Enter book name to search: ")

    found = False
    for book in data["books"]:
        if name.lower() in book["name"].lower():
            print(f"🔍 Found: ID: {book['id']} | Name: {book['name']}")
            found = True

    if not found:
        print("❌ No matching books found.")

def view_issued_books():
    if not data["issued"]:
        print("No books are issued.")
        return

    print("\n📖 Issued Books:")
    for book in data["issued"]:
        print(f"ID: {book['id']} | Name: {book['name']}")

def total_books():
    total = len(data["books"]) + len(data["issued"])
    print(f"📊 Total Books in System: {total}")

# -------------------- MAIN MENU --------------------

def menu():
    while True:
        print("\n====== LIBRARY MANAGEMENT SYSTEM ======")
        print("1. Add Book")
        print("2. View Available Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Search Book")
        print("6. View Issued Books")
        print("7. Total Books Count")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            issue_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            search_book()
        elif choice == "6":
            view_issued_books()
        elif choice == "7":
            total_books()
        elif choice == "8":
            print("Exiting... Thank you!")
            break
        else:
            print("❌ Invalid choice, try again!")

# -------------------- RUN PROGRAM --------------------

if __name__ == "__main__":
    menu()
    print("ISSUE BOOK FEATURE")