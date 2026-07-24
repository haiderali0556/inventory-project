from inventory import Inventory
from models import Item


def main():
    inventory = Inventory("inventory.json")

    while True:
        print("\n========== Inventory Management System ==========")
        print("1. Add Item")
        print("2. Remove Item")
        print("3. Update Item")
        print("4. List Items")
        print("5. Quit")

        choice = input("\nEnter your choice: ")

        # -------------------- Add Item --------------------
        if choice == "1":

            name = input("Enter item name: ").strip()

            if name == "":
                print("Item name cannot be empty.")
                continue

            try:
                quantity = int(input("Enter quantity: "))
                price = float(input("Enter price: "))
            except ValueError:
                print("Quantity must be an integer and price must be a number.")
                continue

            sku = input("Enter SKU: ").strip()

            if sku == "":
                print("SKU cannot be empty.")
                continue

            if inventory.find_by_sku(sku):
                print("An item with this SKU already exists.")
                continue

            try:
                item = Item(name, quantity, price, sku)
                inventory.add_item(item)
                print("Item added successfully.")

            except ValueError as e:
                print(e)

        # -------------------- Remove Item --------------------
        elif choice == "2":

            sku = input("Enter SKU to remove: ")

            if inventory.remove_item(sku):
                print("Item removed successfully.")
            else:
                print("Item not found.")

        # -------------------- Update Item --------------------
        elif choice == "3":

            sku = input("Enter SKU of the item to update: ")

            item = inventory.find_by_sku(sku)

            if item is None:
                print("Item not found.")
                continue

            print("Leave a field blank to keep its current value.")

            name = input(f"New name ({item.name}): ").strip()

            quantity = input(f"New quantity ({item.quantity}): ").strip()

            price = input(f"New price ({item.price}): ").strip()

            changes = {}

            if name != "":
                changes["name"] = name

            if quantity != "":
                try:
                    changes["quantity"] = int(quantity)
                except ValueError:
                    print("Invalid quantity.")
                    continue

            if price != "":
                try:
                    changes["price"] = float(price)
                except ValueError:
                    print("Invalid price.")
                    continue

            try:
                inventory.update_item(sku, **changes)
                print("Item updated successfully.")

            except ValueError as e:
                print(e)

        # -------------------- List Items --------------------
        elif choice == "4":

            items = inventory.list_items()

            if len(items) == 0:
                print("Inventory is empty.")

            else:
                print("\nInventory:")
                print("-" * 60)

                for item in items:
                    print(item)

        # -------------------- Quit --------------------
        elif choice == "5":

            print("Goodbye!")
            break

        # -------------------- Invalid Choice --------------------
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()