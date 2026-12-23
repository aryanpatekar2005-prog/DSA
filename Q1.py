class Node:
    def __init__(self, pid, name, qty, price):
        self.pid = pid
        self.name = name
        self.qty = qty
        self.price = price
        self.next = None


class Supermarket:
    def __init__(self):
        self.head = None

    # 1. Add a new product
    def add(self, pid, name, qty, price):
        new_node = Node(pid, name, qty, price)
        if self.head is None:
            self.head = new_node
        else:
            curr = self.head
            while curr.next:
                curr = curr.next
            curr.next = new_node
        print("Product added.")

    # 2. Search for a product using Product ID
    def search(self, pid):
        curr = self.head
        while curr:
            if curr.pid == pid:
                print(f"Found -> ID: {curr.pid}, Name: {curr.name}, Qty: {curr.qty}, Price: ${curr.price}")
                return
            curr = curr.next
        print("Product not found.")

    # 3. Update product quantity
    def update_qty(self, pid, new_qty):
        curr = self.head
        while curr:
            if curr.pid == pid:
                curr.qty = new_qty
                print("Quantity updated.")
                return
            curr = curr.next
        print("Product not found.")

    # 4. Delete a product that is discontinued
    def delete(self, pid):
        if self.head is None:
            print("List is empty.")
            return

        if self.head.pid == pid:
            self.head = self.head.next
            print("Product deleted.")
            return

        curr = self.head
        while curr.next:
            if curr.next.pid == pid:
                curr.next = curr.next.next
                print("Product deleted.")
                return
            curr = curr.next
        print("Product not found.")

    # 5. Display all products
    def display_all(self):
        if self.head is None:
            print("No products available.")
            return

        curr = self.head
        while curr:
            print(f"ID: {curr.pid} | Name: {curr.name} | Qty: {curr.qty} | Price: ${curr.price}")
            curr = curr.next

    # 6. Find the product with the highest price
    def highest_price(self):
        if self.head is None:
            print("List is empty.")
            return

        highest = self.head
        curr = self.head.next
        while curr:
            if curr.price > highest.price:
                highest = curr
            curr = curr.next
        print(f"Highest Priced -> {highest.name} (${highest.price})")

    # 7. Display products whose quantity is below a specified limit
    def low_stock(self, limit):
        curr = self.head
        while curr:
            if curr.qty < limit:
                print(f"ID: {curr.pid} | Name: {curr.name} | Qty: {curr.qty}")
            curr = curr.next


# --- Menu using match-case (Python's switch) ---
store = Supermarket()

while True:
    print("\n1.Add  2.Search  3.Update Qty  4.Delete  5.Display All  6.Highest Price  7.Low Stock  0.Exit")
    choice = input("Choice: ")

    match choice:
        case "1":
            pid = int(input("ID: "))
            name = input("Name: ")
            qty = int(input("Qty: "))
            price = float(input("Price: "))
            store.add(pid, name, qty, price)
        case "2":
            store.search(int(input("ID to search: ")))
        case "3":
            store.update_qty(int(input("ID: ")), int(input("New Qty: ")))
        case "4":
            store.delete(int(input("ID to delete: ")))
        case "5":
            store.display_all()
        case "6":
            store.highest_price()
        case "7":
            store.low_stock(int(input("Quantity limit: ")))
        case "0":
            print("Exiting...")
            break
        case _:
            print("Invalid choice.")