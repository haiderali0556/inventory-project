import json
import os
from item import Item


class Inventory:
    def __init__(self, filepath):
        self.filepath = filepath
        self.items = []
        self.load()

    # Load data from JSON file
    def load(self):
        if not os.path.exists(self.filepath):
            self.items = []
            return

        try:
            with open(self.filepath, "r") as file:

                # Handle empty file
                if os.path.getsize(self.filepath) == 0:
                    self.items = []
                    return

                data = json.load(file)

                self.items = []

                for item_data in data:
                    item = Item.from_dict(item_data)
                    self.items.append(item)

        except json.JSONDecodeError:
            print("Error: inventory.json is corrupted or contains invalid JSON.")
            self.items = []

        except Exception as e:
            print(f"Error loading inventory: {e}")
            self.items = []

    # Save data to JSON file
    def save(self):
        try:
            with open(self.filepath, "w") as file:
                data = []

                for item in self.items:
                    data.append(item.to_dict())

                json.dump(data, file, indent=4)

        except Exception as e:
            print(f"Error saving inventory: {e}")

    # Add a new item
    def add_item(self, item):
        self.items.append(item)
        self.save()

    # Remove item by SKU
    def remove_item(self, sku):
        for item in self.items:
            if item.sku == sku:
                self.items.remove(item)
                self.save()
                return True

        print("Item with this SKU does not exist.")
        return False

    # Update an existing item
    def update_item(self, sku, **changes):
        item = self.find_by_sku(sku)

        if item is None:
            print("Item with this SKU does not exist.")
            return False

        if "name" in changes:
            item.name = changes["name"]

        if "quantity" in changes:
            item.quantity = changes["quantity"]

        if "price" in changes:
            item.price = changes["price"]

        if "sku" in changes:
            item.sku = changes["sku"]

        self.save()
        return True

    # Return items sorted by name
    def list_items(self):
        return sorted(self.items, key=lambda item: item.name.lower())

    # Find item using SKU
    def find_by_sku(self, sku):
        for item in self.items:
            if item.sku == sku:
                return item

        return None