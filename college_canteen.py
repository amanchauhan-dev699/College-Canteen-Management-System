
from collections import deque
import time

products = {}
product_codes = set()
orders = deque()
history = []
categories = {"Grocery": {}}


# Linked List
class Node:
    def __init__(self, code):
        self.code = code
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, code):
        node = Node(code)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def display(self):
        current = self.head
        print("HEAD", end="")
        while current:
            print(" ->", products[current.code]["name"], end="")
            current = current.next
        print(" -> None")


# Add Product
def add_product():
    code = input("Code: ").strip().upper()
    name = input("Name: ").strip()
    category = input("Category: ").strip().title()

    if not code or not name or not category or code in product_codes:
        print("Invalid or duplicate product!")
        return

    try:
        quantity = int(input("Quantity: "))
        if quantity < 0:
            print("Invalid quantity!")
            return
    except ValueError:
        print("Enter a valid number!")
        return

    products[code] = {
        "name": name,
        "quantity": quantity,
        "category": category
    }

    product_codes.add(code)
    categories["Grocery"].setdefault(category, {})[code] = name
    print("Product added successfully!")


# Display Products
def display_products():
    if not products:
        print("No products available.")
    for code, p in products.items():
        print(code, p)


# Search Product
def search_product():
    code = input("Enter code: ").strip().upper()
    if code in products:
        p = products[code]
        print(p)
        history.append(code)
    else:
        print("Product not found.")


# Add Order
def add_order():
    code = input("Product code: ").strip().upper()
    if code not in products:
        print("Product not found!")
        return

    try:
        qty = int(input("Order quantity: "))
        if qty <= 0 or qty > products[code]["quantity"]:
            print("Invalid quantity or insufficient stock!")
            return
    except ValueError:
        print("Invalid quantity!")
        return

    orders.append({"code": code, "quantity": qty})
    print("Order added!")


# Process Order
def process_order():
    if not orders:
        print("No pending orders.")
        return

    order = orders.popleft()
    code = order["code"]
    qty = order["quantity"]

    if products[code]["quantity"] >= qty:
        products[code]["quantity"] -= qty
        print("Order processed:", products[code]["name"])
        print("Remaining stock:", products[code]["quantity"])
    else:
        print("Insufficient stock!")

    print("Pending orders:", len(orders))


# View Orders
def view_orders():
    if not orders:
        print("No pending orders.")
    for order in orders:
        print(order)


# Search History
def view_history():
    if not history:
        print("History empty.")
    for code in reversed(history):
        print(code, products[code]["name"])


# Previous Product
def previous_product():
    if len(history) < 2:
        print("No previous product.")
        return

    history.pop()
    code = history[-1]
    print("Previous:", code, products[code]["name"])


# Linked List
def display_linked_list():
    linked = LinkedList()
    for code in products:
        linked.append(code)
    if linked.head:
        linked.display()
    else:
        print("Linked list empty.")


# Category Tree
def display_categories():
    print("Grocery")
    for category, items in categories["Grocery"].items():
        print(" ", category)
        for name in items.values():
            print("   ", name)


# Performance Test
def performance_test():
    for size in [100, 1000, 10000]:
        data = {f"P{i:05d}": i for i in range(size)}
        records = list(data.items())
        target = f"P{size-1:05d}"
        count = 1000

        start = time.perf_counter()
        for _ in range(count):
            data.get(target)
        dictionary_time = (time.perf_counter()-start)/count

        start = time.perf_counter()
        for _ in range(count):
            next((v for k, v in records if k == target), None)
        linear_time = (time.perf_counter()-start)/count

        print("\nRecords:", size)
        print("Dictionary:", dictionary_time)
        print("Linear Search:", linear_time)


# Main Menu
def main():
    while True:
        print("""
========== GROCERY SHOP SYSTEM ==========
1. Add Product
2. Display Products
3. Search Product
4. Add Order
5. Process Order
6. Pending Orders
7. View Search History
8. Previous Product
9. Display Linked List
10. Display Categories
11. Performance Test
12. Exit
""")

        choice = input("Enter choice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            display_products()
        elif choice == "3":
            search_product()
        elif choice == "4":
            add_order()
        elif choice == "5":
            process_order()
        elif choice == "6":
            view_orders()
        elif choice == "7":
            view_history()
        elif choice == "8":
            previous_product()
        elif choice == "9":
            display_linked_list()
        elif choice == "10":
            display_categories()
        elif choice == "11":
            performance_test()
        elif choice == "12":
            print("Thank you! Program exited.")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
