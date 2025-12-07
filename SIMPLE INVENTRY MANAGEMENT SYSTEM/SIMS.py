import json
class Item:
    def __init__(self, name, quantity, price):
        self.name = name
        self.price = price
        self.quantity = quantity
    def update(self, quantity, price):
        self.quantity = quantity
        self.price = price
    def to_dict(self):
        return {
            'name': self.name,
            'quantity': self.quantity,
            'price': self.price
        }
    @staticmethod
    def from_dict(name, data):
        return Item(name, data['quantity'], data['price'])
class Inventory:
    def __init__(self):
        self.items = {}
    def add_item(self):
        name = input("Please enter item name: ").strip()
        quantity = int(input("Please enter quantity: "))
        price = float(input("Please enter price: "))        
        if name in self.items:
            self.items[name].update(quantity, price)
            print(f"Item '{name}' updated successfully.")
        else:
            self.items[name] = Item(name, quantity, price)
            print(f"Item '{name}' added successfully.")
    def view_items(self):
        if not self.items:
            print("Inventory is empty.")
        else:
            print('\n Current Inventory:')
            for name, item in self.items.items():
                print(f"Name: {item.name}| Quantity: {item.quantity} | Price: {item.price:.2f}")
    def update_items(self):
        name = input("Please enter item name to update: ").strip()
        if name in self.items:
            quantity = int(input("Please enter new quantity: "))
            price = float(input("Please enter new price: "))
            self.items[name].update(quantity, price)
            print(f"Item '{name}' updated successfully.")
        else:
            print(f"Item '{name}' not found in the inventory.")
    def delete_item(self):
        name = input("Please enter item name to delete: ").strip()
        if name in self.items:
            del self.items[name]
            print(f"Item '{name}' deleted successfully.")
        else:
            print(f"Item '{name}' not found in the inventory.")
    def save_inventory(self):
        filename = input("Please enter filename to save inventory (default: inventory.json): ").strip() or 'Inventory.json'
        with open(filename, 'w') as file:
            json.dump({name: item.to_dict() for name, item in self.items.items()}, file, indent=4)
            print(f"Inventory saved to '{filename}'.")
    def load_inventory(self):
        filename = input("Please enter filename to load inventory (default: inventory.json): ").strip() or 'Inventory.json'
        try:
            with open(filename, 'r') as file:
                data = json.load(file)
                self.items = {name: Item.from_dict(name, item) for name, item in data.items()}
                print(f"Inventory loaded from '{filename}'.")
        except FileNotFoundError:
            print(f"File '{filename}' not found.")
        except json.JSONDecodeError:
            print(f"Error reading data from '{filename}'.")
if __name__ == "__main__":
    inventory = Inventory()
    while True:
        print("\nInventory Management System")
        print('''
        1. Add Item
        2. View Items
        3. Update Item
        4. Delete Item
        5. Save Inventory
        6. Load Inventory
        7. Exit
        ''')
        choice = input("Please select an option (1-7): ").strip()
        if choice == '1':
            inventory.add_item()
        elif choice == '2':
            inventory.view_items()
        elif choice == '3':
            inventory.update_items()
        elif choice == '4':
            inventory.delete_item()
        elif choice == '5':
            inventory.save_inventory()
        elif choice == '6':
            inventory.load_inventory()
        elif choice == '7':
            print("Thank you for using Inventory Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")