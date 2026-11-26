
import json
import os

class Inventory:
    def __init__(self):
        self.filename = "inventory.json"
        self.items = self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    return json.load(file)
            except (json.JSONDecodeError, OSError):
                return []
        return []

    def save_data(self):
        with open(self.filename, "w") as file:
            json.dump(self.items, file, indent=4)

    def add_item(self):
        try:
            item_id = input("Enter Item ID: ")

            if any(item["id"] == item_id for item in self.items):
                print("Item ID already exists!")
                return

            name = input("Enter Item Name: ")
            quantity = int(input("Enter Quantity: "))
            price = float(input("Enter Price: "))

            if quantity < 0 or price < 0:
                print("Quantity and price cannot be negative!")
                return

            item = {
                "id": item_id,
                "name": name,
                "quantity": quantity,
                "price": price
            }

            self.items.append(item)
            self.save_data()
            print("Item added successfully!")

        except ValueError:
            print("Please enter valid numbers for quantity and price.")

    def view_items(self):
        if not self.items:
            print("No items found!")
            return

        print("\n--- INVENTORY LIST ---")
        for item in self.items:
            print(
                f"ID: {item['id']} | "
                f"Name: {item['name']} | "
                f"Quantity: {item['quantity']} | "
                f"Price: Rs.{item['price']}"
            )
    
    def search_item(self):
        item_id = input("Enter Item ID to search: ")

        for item in self.items:
            if item["id"] == item_id:
                print("\nItem Found!")
                print(item)
                return

        print("Item not found!")

    def update_item(self):
        item_id = input("Enter Item ID to update: ")

        for item in self.items:
            if item["id"] == item_id:
                try:
                    item["name"] = input("Enter new name: ")
                    item["quantity"] = int(input("Enter new quantity: "))
                    item["price"] = float(input("Enter new price: "))

                    if item["quantity"] < 0 or item["price"] < 0:
                        print("Quantity and price cannot be negative!")
                        return

                    self.save_data()
                    print("Item updated successfully!")
                except ValueError:
                    print("Please enter valid numbers!")
                return

        print("Item not found!")

    def delete_item(self):
        item_id = input("Enter Item ID to delete: ")

        for item in self.items:
            if item["id"] == item_id:
                self.items.remove(item)
                self.save_data()
                print("Item deleted successfully!")
                return

        print("Item not found!")
       

def main():
    inventory = Inventory()

    while True:
        print("\n===== INVENTORY MANAGEMENT =====")
        
        print("\n===== INVENTORY MANAGEMENT =====")
        print("1. Add Item")
        print("2. View Items")
        print("3. Search Item")
        print("4. Update Item")
        print("5. Delete Item")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            inventory.add_item()
        elif choice == "2":
            inventory.view_items()
        elif choice == "3":
            inventory.search_item()
        elif choice == "4":
            inventory.update_item()
        elif choice == "5":
            inventory.delete_item()
        elif choice == "6":
            print("Thank you for using Inventory Management!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()