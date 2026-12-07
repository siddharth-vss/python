# Assignment 4 - Q8
# Parent class Device. Child class Laptop using super() to initialize parent attributes.

class Device:
    def __init__(self, brand, model_number):
        self.brand = brand
        self.model_number = model_number

class Laptop(Device):
    def __init__(self, brand, model_number, ram, storage_capacity):
        super().__init__(brand, model_number)
        self.ram = ram
        self.storage_capacity = storage_capacity

    def display(self):
        print("Brand:", self.brand)
        print("Model Number:", self.model_number)
        print("RAM:", self.ram, "GB")
        print("Storage:", self.storage_capacity, "GB")

laptop = Laptop("Dell", "Inspiron 15 3511", 8, 512)
print("Laptop Details:")
print("-" * 25)
laptop.display()

# -------Output-------
# Laptop Details:
# Brand: Dell
# Model Number: Inspiron 15 3511
# RAM: 8 GB
# Storage: 512 GB
