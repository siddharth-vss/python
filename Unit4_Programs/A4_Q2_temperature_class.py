# Assignment 4 - Q2
# Class Temperature with instance method, class method, and static method.

class Temperature:
    unit = "Celsius / Fahrenheit"

    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        fahrenheit = (self.celsius * 9/5) + 32
        print("{}°C = {}°F".format(self.celsius, fahrenheit))

    @classmethod
    def display_unit(cls):
        print("Measurement Unit:", cls.unit)

    @staticmethod
    def is_below_freezing(celsius):
        if celsius < 0:
            print("{}°C is below freezing point.".format(celsius))
        else:
            print("{}°C is NOT below freezing point.".format(celsius))

t1 = Temperature(100)
t2 = Temperature(0)
t3 = Temperature(-10)

print("--- Instance Method (Celsius to Fahrenheit) ---")
t1.to_fahrenheit()
t2.to_fahrenheit()
t3.to_fahrenheit()

print("\n--- Class Method ---")
Temperature.display_unit()

print("\n--- Static Method ---")
Temperature.is_below_freezing(25)
Temperature.is_below_freezing(0)
Temperature.is_below_freezing(-10)

# -------Output-------
# --- Instance Method ---
# 100°C = 212.0°F
# 0°C = 32.0°F
# -10°C = 14.0°F
# --- Class Method ---
# Measurement Unit: Celsius / Fahrenheit
# --- Static Method ---
# 25°C is NOT below freezing point.
# 0°C is NOT below freezing point.
# -10°C is below freezing point.
