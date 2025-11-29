import json
import os
import os
print("📂 The file is being saved here:", os.getcwd())

from datetime import datetime

# Define the file where we store data
DATA_FILE = "inventory_data.json"

class InventoryManager:
    """
    A class to manage inventory operations: Add, Update, View, and Alert.
    This mimics a basic ERP system logic.
    """
    def __init__(self):
        self.inventory = self.load_data()

    def load_data(self):
        """Loads data from the JSON file. If file doesn't exist, returns empty dict."""
        if not os.path.exists(DATA_FILE):
            return {}
        try:
            with open(DATA_FILE, 'r') as file:
                return json.load(file)
        except (json.JSONDecodeError, IOError):
            return {}

    def save_data(self):
        """Saves the current inventory state to the JSON file."""
        with open(DATA_FILE, 'w') as file:
            json.dump(self.inventory, file, indent=4)
        print("✅ Data saved successfully.")

    def add_product(self, product_id, name, price, qty):
        """Adds a new product or updates existing one."""
        if product_id in self.inventory:
            print(f"⚠️ Product ID {product_id} already exists. Use 'Update' instead.")
            return

        self.inventory[product_id] = {
            "name": name,
            "price": float(price),
            "quantity": int(qty),
            "last_updated": str(datetime.now())
        }
        self.save_data()
        print(f"📦 Added product: {name}")

    def update_stock(self, product_id, qty):
        """Updates stock quantity for an existing product."""
        if product_id in self.inventory:
            current_qty = self.inventory[product_id]["quantity"]
            new_qty = current_qty + int(qty)
            self.inventory[product_id]["quantity"] = new_qty
            self.save_data()
            print(f"🔄 Stock updated. New Quantity for {self.inventory[product_id]['name']}: {new_qty}")
        else:
            print("❌ Error: Product ID not found.")

    def generate_report(self):
        """Prints a table of all products and total value."""
        print("\n" + "="*50)
        print(f"{'ID':<10} {'Name':<20} {'Qty':<10} {'Price':<10}")
        print("-" * 50)
        
        total_value = 0
        for pid, details in self.inventory.items():
            value = details['quantity'] * details['price']
            total_value += value
            
            # Check for Low Stock (Business Logic)
            alert = "LOW STOCK!" if details['quantity'] < 5 else ""
            
            print(f"{pid:<10} {details['name']:<20} {details['quantity']:<10} {details['price']:<10} {alert}")
            
        print("-" * 50)
        print(f"💰 Total Inventory Value: ₹{total_value}")
        print("="*50 + "\n")

# --- MAIN EXECUTION FLOW ---
if __name__ == "__main__":
    system = InventoryManager()
    
    while True:
        print("\n1. Add Product  2. Add Stock  3. View Report  4. Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            pid = input("Enter Product ID: ")
            name = input("Enter Name: ")
            price = input("Enter Price: ")
            qty = input("Enter Quantity: ")
            system.add_product(pid, name, price, qty)
        
        elif choice == '2':
            pid = input("Enter Product ID: ")
            qty = input("Enter Quantity to Add: ")
            system.update_stock(pid, qty)

        elif choice == '3':
            system.generate_report()
            
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid Choice")