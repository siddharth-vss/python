# Assignment 4 - Q13
# Parent class Transport. Child classes Bus and Taxi override calculate_fare().

class Transport:
    def calculate_fare(self, distance):
        print("Calculating fare for {} km".format(distance))

class Bus(Transport):
    def calculate_fare(self, distance):
        rate = 2
        fare = distance * rate
        print("Bus Fare for {} km: Rs. {}".format(distance, fare))
        print("(Rate: Rs. {} per km)".format(rate))

class Taxi(Transport):
    def calculate_fare(self, distance):
        base_fare = 50
        rate = 15
        fare = base_fare + distance * rate
        print("Taxi Fare for {} km: Rs. {}".format(distance, fare))
        print("(Base fare: Rs. {}, Rate: Rs. {} per km)".format(base_fare, rate))

bus = Bus()
taxi = Taxi()

print("--- Bus ---")
bus.calculate_fare(30)

print("\n--- Taxi ---")
taxi.calculate_fare(30)

# -------Output-------
# --- Bus ---
# Bus Fare for 30 km: Rs. 60
# (Rate: Rs. 2 per km)
# --- Taxi ---
# Taxi Fare for 30 km: Rs. 500
# (Base fare: Rs. 50, Rate: Rs. 15 per km)
