# Assignment 4 - Q1
# Class Vehicle with inheritance. ElectricVehicle inherits Vehicle.
# Display the vehicle with the highest battery capacity.

class Vehicle:
    def __init__(self, vehicle_number, brand):
        self.vehicle_number = vehicle_number
        self.brand = brand

class ElectricVehicle(Vehicle):
    def __init__(self, vehicle_number, brand, battery_capacity, price):
        super().__init__(vehicle_number, brand)
        self.battery_capacity = battery_capacity
        self.price = price

    def display(self):
        print("Vehicle Number:", self.vehicle_number)
        print("Brand:", self.brand)
        print("Battery Capacity:", self.battery_capacity, "kWh")
        print("Price: Rs.", self.price)

ev1 = ElectricVehicle("MH01AB1234", "Tata", 40.5, 1500000)
ev2 = ElectricVehicle("MH02CD5678", "Hyundai", 72.6, 2200000)
ev3 = ElectricVehicle("MH03EF9012", "BYD", 60.0, 1900000)

vehicles = [ev1, ev2, ev3]

print("All Electric Vehicles:")
print("-" * 35)
for ev in vehicles:
    ev.display()
    print("-" * 35)

highest = max(vehicles, key=lambda v: v.battery_capacity)
print("\nVehicle with Highest Battery Capacity:")
highest.display()

# -------Output-------
# Vehicle with Highest Battery Capacity:
# Vehicle Number: MH02CD5678
# Brand: Hyundai
# Battery Capacity: 72.6 kWh
# Price: Rs. 2200000
