
from collections import deque
import time


# ==========================================
# 1. INITIALIZE DATA STRUCTURES
# ==========================================

products = {}                 # Dictionary
product_codes = set()         # Set
orders = deque()              # Queue
history = []                  # Stack

categories = {
    "Grocery": {}
}


# ==========================================
# 2. SINGLY LINKED LIST
# ==========================================

class Node:
    def __init__(self, code):
        self.code = code
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, code):
        new_node = Node(code)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def display(self):
        if self.head is None:
            print("Linked list is empty.")
            return

        current = self.head

        print("HEAD", end="")

        while current is not None:
            product = products.get(current.code)

            if product:
                print(f" -> {product['name']}", end="")

            current = current.next

        print(" -> None")


# ==========================================
# 3. ADD PRODUCT
# ==========================================

def add_product():

    print("\n========== ADD PRODUCT ==========")

    code = input("Enter product code: ").strip().upper()
    name = input("Enter product name: ").strip()

    if not code or not name:
        print("Code and name cannot be blank.")
        return

    if code in product_codes:
        print("Product code already exists!")
        return

    quantity_input = input("Enter quantity: ").strip()

    try:
        quantity = int(quantity_input)

        if quantity < 0:
            print("Quantity cannot be negative.")
            return

    except ValueError:
        print("Please enter a valid integer quantity.")
        return

    category = input("Enter category: ").strip().title()

    if not category:
        print("Category cannot be blank.")
        return

    products[code] = {
        "name": name,
        "quantity": quantity,
        "category": category
    }

    product_codes.add(code)

    categories["Grocery"].setdefault(category, {})
    categories["Grocery"][category][code] = name

    print("\nProduct added successfully!")


# ==========================================
# 4. DISPLAY PRODUCTS
# ==========================================

def display_products():

    print("\n========== ALL PRODUCTS ==========")

    if not products:
        print("No products available.")
        return

    for code, details in products.items():

        print(
            f"{code} | "
            f"{details['name']} | "
            f"{details['quantity']} | "
            f"{details['category']}"
        )


# ==========================================
# 5. SEARCH PRODUCT
# ==========================================

def search_product():

    print("\n========== SEARCH PRODUCT ==========")

    code = input("Enter product code: ").strip().upper()

    product = products.get(code)

    if product:

        print("\nProduct Found!")

        print(
            f"{product['name']} | "
            f"Quantity: {product['quantity']} | "
            f"{product['category']}"
        )

        # Push successful search onto stack
        history.append(code)

    else:
        print("Product not found.")


# ==========================================
# 6. ADD ORDER
# ==========================================

def add_order():

    print("\n========== ADD ORDER ==========")

    code = input("Enter product code: ").strip().upper()

    if code not in products:
        print("Unknown product code.")
        return

    quantity_input = input("Enter order quantity: ").strip()

    try:
        quantity = int(quantity_input)

        if quantity <= 0:
            print("Order quantity must be positive.")
            return

    except ValueError:
        print("Invalid quantity. Enter an integer.")
        return

    if quantity > products[code]["quantity"]:
        print("Insufficient stock. Order rejected.")
        return

    order = {
        "code": code,
        "quantity": quantity
    }

    orders.append(order)

    print("Order added to queue successfully!")


# ==========================================
# 7. PROCESS ORDER
# ==========================================

def process_order():

    print("\n========== PROCESS ORDER ==========")

    if not orders:
        print("No pending orders.")
        return

    # Remove oldest order
    order = orders.popleft()

    code = order["code"]
    quantity = order["quantity"]

    product = products.get(code)

    if product and product["quantity"] >= quantity:

        product["quantity"] -= quantity

        print(
            f"Processed: {code} - "
            f"{product['name']}, {quantity} units"
        )

        print(f"Remaining stock: {product['quantity']}")

    else:

        print(
            f"Order could not be fulfilled for {code}. "
            "Insufficient stock."
        )

    print(f"Pending orders: {len(orders)}")


# ==========================================
# 8. VIEW PENDING ORDERS
# ==========================================

def view_orders():

    print("\n========== PENDING ORDERS ==========")

    if not orders:
        print("No pending orders.")
        return

    for i, order in enumerate(orders, start=1):

        code = order["code"]
        quantity = order["quantity"]

        product = products[code]

        print(
            f"Order {i}: "
            f"{code} - {product['name']} - "
            f"{quantity} units"
        )


# ==========================================
# 9. VIEW SEARCH HISTORY
# ==========================================

def view_history():

    print("\n========== SEARCH HISTORY ==========")

    if not history:
        print("Search history is empty.")
        return

    # Newest search first
    for code in reversed(history):

        product = products.get(code)

        if product:
            print(f"{code} - {product['name']}")


# ==========================================
# 10. PREVIOUS PRODUCT
# ==========================================

def previous_product():

    print("\n========== PREVIOUS PRODUCT ==========")

    if len(history) < 2:
        print("No previous product available.")
        return

    # Remove latest search
    history.pop()

    # Read previous search
    previous_code = history[-1]

    product = products.get(previous_code)

    if product:

        print(
            f"Previous Product: "
            f"{previous_code} - {product['name']}"
        )


# ==========================================
# 11. DISPLAY LINKED LIST
# ==========================================

def display_linked_list():

    print("\n========== LINKED LIST ==========")

    # Rebuild to avoid stale product data
    linked_list = LinkedList()

    for code in products:
        linked_list.append(code)

    linked_list.display()


# ==========================================
# 12. DISPLAY CATEGORY TREE
# ==========================================

def display_categories():

    print("\n========== CATEGORY TREE ==========")

    if not categories["Grocery"]:
        print("Category tree is empty.")
        return

    print("Grocery")

    for category, items in categories["Grocery"].items():

        print(f"  {category}")

        for code, name in items.items():

            print(f"    {name} ({code})")


# ==========================================
# 13. PERFORMANCE TEST
# ==========================================

def performance_test():

    print("\n========== PERFORMANCE TEST ==========")

    search_count = 1000

    for size in [100, 1000, 10000]:

        # Generate separate dummy dataset
        test_products = {
            f"P{i:05d}": {
                "name": f"Product {i}",
                "quantity": 100
            }
            for i in range(size)
        }

        # Equivalent records for linear search
        test_records = list(test_products.items())

        target = f"P{size - 1:05d}"

        # Dictionary lookup
        start = time.perf_counter()

        for _ in range(search_count):
            result = test_products.get(target)

        dictionary_time = (
            time.perf_counter() - start
        ) / search_count

        # Linear search
        start = time.perf_counter()

        for _ in range(search_count):

            result = None

            for code, details in test_records:

                if code == target:
                    result = details
                    break

        linear_time = (
            time.perf_counter() - start
        ) / search_count

        print("\n--------------------------------")

        print(f"Records: {size}")
        print(f"Target: {target}")

        print(
            f"Dictionary average: "
            f"{dictionary_time:.10f} seconds"
        )

        print(
            f"Linear search average: "
            f"{linear_time:.10f} seconds"
        )

        # Temporary datasets are released
        del test_products
        del test_records


# ==========================================
# 14. MAIN MENU
# ==========================================

def main():

    print("\n====================================")
    print("       GROCERY SHOP SYSTEM")
    print("====================================")

    print("Grocery Shop System Started Successfully")

    while True:

        print("\n========== MAIN MENU ==========")

        print("1. Add Product")
        print("2. Display Products")
        print("3. Search Product")
        print("4. Add Order")
        print("5. Process Order")
        print("6. Pending Orders")
        print("7. View Search History")
        print("8. Previous Product")
        print("9. Display Linked List")
        print("10. Display Categories")
        print("11. Performance Test")
        print("12. Exit")

        choice = input("\nEnter your choice: ").strip()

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
            print("\nThank you for using Grocery Shop System!")
            print("Program exited successfully.")
            break

        else:
            print("Invalid choice! Please select 1 to 12.")


# ==========================================
# 15. RUN PROGRAM
# ==========================================

if __name__ == "__main__":
    main()
