# Assignment 4 - Q6
# Multiple inheritance: Inventory inherits both Product and Supplier.

class Product:
    def __init__(self, product_id, product_name):
        self.product_id = product_id
        self.product_name = product_name

class Supplier:
    def __init__(self, supplier_name, contact_number):
        self.supplier_name = supplier_name
        self.contact_number = contact_number

class Inventory(Product, Supplier):
    def __init__(self, product_id, product_name, supplier_name, contact_number, quantity):
        Product.__init__(self, product_id, product_name)
        Supplier.__init__(self, supplier_name, contact_number)
        self.quantity = quantity

    def display(self):
        print("Product ID:", self.product_id)
        print("Product Name:", self.product_name)
        print("Supplier Name:", self.supplier_name)
        print("Contact Number:", self.contact_number)
        print("Quantity in Stock:", self.quantity)

item = Inventory("P101", "Laptop", "TechSupplies Pvt Ltd", "9876543210", 50)
print("Inventory Details:")
print("-" * 30)
item.display()

# -------Output-------
# Product ID: P101
# Product Name: Laptop
# Supplier Name: TechSupplies Pvt Ltd
# Contact Number: 9876543210
# Quantity in Stock: 50
