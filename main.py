
from collections import deque
import time



books = {}                      
book_ids = set()              
borrow_requests = deque()     
search_history = []          

categories = {
    "Library": {}
}




class Node:

    def __init__(self, book_id, title):
        self.book_id = book_id
        self.title = title
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None

    def append(self, book_id, title):

        new_node = Node(book_id, title)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def display(self):

        if self.head is None:
            print("Linked List is empty!")
            return

        current = self.head

        print("\nHEAD", end="")

        while current is not None:
            print(f" -> {current.title}", end="")
            current = current.next

        print(" -> None")


# ==========================================
# ADD BOOK
# ==========================================

def add_book():

    print("\n========== ADD BOOK ==========")

    book_id = input("Enter Book ID: ").strip()
    title = input("Enter Book Title: ").strip()
    author = input("Enter Author: ").strip()
    category = input("Enter Category: ").strip()

    if not book_id or not title or not author or not category:
        print("Error: All fields are required!")
        return

    if book_id in book_ids:
        print("Error: Book ID already exists!")
        return

    books[book_id] = {
        "title": title,
        "author": author,
        "category": category,
        "available": True
    }

    book_ids.add(book_id)

    if category not in categories["Library"]:
        categories["Library"][category] = []

    categories["Library"][category].append(title)

    print("\nBook added successfully!")



def display_books():

    print("\n========== ALL BOOKS ==========")

    if not books:
        print("No books available!")
        return

    for book_id, details in books.items():

        status = "Available" if details["available"] else "Borrowed"

        print("\nBook ID:", book_id)
        print("Title:", details["title"])
        print("Author:", details["author"])
        print("Category:", details["category"])
        print("Availability:", status)


# ==========================================
# SEARCH BOOK
# ==========================================

def search_book():

    print("\n========== SEARCH BOOK ==========")

    book_id = input("Enter Book ID: ").strip()

    book = books.get(book_id)

    if book is None:
        print("Error: Book not found!")
        return

    print("\nBook Found!")

    print("Book ID:", book_id)
    print("Title:", book["title"])
    print("Author:", book["author"])
    print("Category:", book["category"])
    print("Availability:",
          "Available" if book["available"] else "Borrowed")

    # Store successful search in stack
    search_history.append(book_id)



def add_borrow_request():

    print("\n========== BORROW BOOK ==========")

    book_id = input("Enter Book ID: ").strip()

    if book_id not in books:
        print("Error: Book does not exist!")
        return

    if not books[book_id]["available"]:
        print("Error: Book is already borrowed!")
        return

    # Prevent duplicate pending requests
    if book_id in borrow_requests:
        print("Error: Request already exists!")
        return

    borrow_requests.append(book_id)

    print("Borrowing request added successfully!")


def process_borrow_request():

    print("\n========== PROCESS REQUEST ==========")

    if not borrow_requests:
        print("No borrowing requests available!")
        return

    # Remove oldest request (FIFO)
    book_id = borrow_requests.popleft()

    book = books[book_id]

    print("Processing Request:", book_id)

    if book["available"]:

        book["available"] = False

        print("Book:", book["title"])
        print("Status: Borrowed")

    else:
        print("Book is unavailable!")

    print("Remaining Requests:", len(borrow_requests))



def view_borrow_requests():

    print("\n========== PENDING REQUESTS ==========")

    if not borrow_requests:
        print("No pending requests!")
        return

    for number, book_id in enumerate(borrow_requests, start=1):

        print(number, "-", book_id, "-", books[book_id]["title"])

    print("Total Pending Requests:", len(borrow_requests))


# ==========================================
# VIEW SEARCH HISTORY
# ==========================================

def view_search_history():

    print("\n========== SEARCH HISTORY ==========")

    if not search_history:
        print("No search history available!")
        return

    # Most recent search first
    for number, book_id in enumerate(reversed(search_history), start=1):

        print(number, "-", book_id, "-", books[book_id]["title"])


# ==========================================
# PREVIOUS SEARCH
# ==========================================

def previous_search():

    print("\n========== PREVIOUS SEARCH ==========")

    if len(search_history) < 2:
        print("No previous search available!")
        return

    # Remove latest search
    search_history.pop()

    # Get previous search
    book_id = search_history[-1]

    book = books[book_id]

    print("Previous Book Found!")
    print("Book ID:", book_id)
    print("Title:", book["title"])
    print("Author:", book["author"])
    print("Category:", book["category"])



def display_linked_list():

    print("\n========== LINKED LIST ==========")

    linked_list = LinkedList()

    for book_id, details in books.items():

        linked_list.append(book_id, details["title"])

    linked_list.display()



def display_categories():

    print("\n========== LIBRARY CATEGORY TREE ==========")

    if not categories["Library"]:
        print("No categories available!")
        return

    print("Library")

    for category, titles in categories["Library"].items():

        print("|--", category)

        for title in titles:
            print("|   |--", title)


# ==========================================
# PERFORMANCE TEST - 10,000 RECORDS
# ==========================================

def performance_test():

    print("\n========== PERFORMANCE TEST ==========")

    # Separate test dictionary
    test_books = {}

    for i in range(10000):

        book_id = f"BK{i:05d}"

        test_books[book_id] = {
            "title": f"Book {i}",
            "author": "Test Author"
        }

    target_id = "BK09999"

    print("Total Records:", len(test_books))
    print("Search Book ID:", target_id)

    print("Book Found:", test_books[target_id]["title"])

    # Measure dictionary lookup
    repetitions = 10000

    start = time.perf_counter()

    for _ in range(repetitions):
        test_books.get(target_id)

    dictionary_time = time.perf_counter() - start

    # Measure linear search
    records = list(test_books.items())

    start = time.perf_counter()

    for _ in range(repetitions):

        for book_id, details in records:

            if book_id == target_id:
                break

    linear_time = time.perf_counter() - start

    print("\nDictionary Search Time:",
          f"{dictionary_time:.6f} seconds")

    print("Linear Search Time:",
          f"{linear_time:.6f} seconds")

    print("\nPerformance test completed!")


# ==========================================
# MAIN MENU
# ==========================================

def main_menu():

    while True:

        print("\n")
        print("=" * 45)
        print("       LIBRARY MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1.  Add Book")
        print("2.  Display All Books")
        print("3.  Search Book")
        print("4.  Add Borrowing Request")
        print("5.  Process Borrowing Request")
        print("6.  View Borrowing Requests")
        print("7.  View Search History")
        print("8.  Go Back to Previous Search")
        print("9.  Display Books Using Linked List")
        print("10. Display Books by Category")
        print("11. Test 10,000 Book Records")
        print("12. Exit")

        print("=" * 45)

        choice = input("Enter your choice (1-12): ").strip()

        if choice == "1":
            add_book()

        elif choice == "2":
            display_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            add_borrow_request()

        elif choice == "5":
            process_borrow_request()

        elif choice == "6":
            view_borrow_requests()

        elif choice == "7":
            view_search_history()

        elif choice == "8":
            previous_search()

        elif choice == "9":
            display_linked_list()

        elif choice == "10":
            display_categories()

        elif choice == "11":
            performance_test()

        elif choice == "12":
            print("\nThank you for using Library Management System!")
            print("Application closed successfully.")
            break

        else:
            print("\nInvalid choice! Please enter a number from 1 to 12.")


# ==========================================
# START APPLICATION
# ==========================================

if __name__ == "__main__":

    print("Library Management System Started Successfully!")

    main_menu()
