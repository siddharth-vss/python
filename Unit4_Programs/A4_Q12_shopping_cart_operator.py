# Assignment 4 - Q12
# Class ShoppingCart with + operator overloading to combine total prices.

class ShoppingCart:
    def __init__(self, items):
        self.items = items
        self.total_price = sum(items.values())

    def __add__(self, other):
        combined_items = {}
        combined_items.update(self.items)
        combined_items.update(other.items)
        return ShoppingCart(combined_items)

    def display(self):
        for item, price in self.items.items():
            print("  {}: Rs. {}".format(item, price))
        print("  Total: Rs.", self.total_price)

cart1 = ShoppingCart({"Book": 350, "Pen": 50, "Notebook": 120})
cart2 = ShoppingCart({"Bag": 800, "Water Bottle": 250})

print("Cart 1:")
cart1.display()

print("\nCart 2:")
cart2.display()

combined = cart1 + cart2
print("\nCombined Cart (Cart1 + Cart2):")
combined.display()

# -------Output-------
# Cart 1:
#   Book: Rs. 350
#   Pen: Rs. 50
#   Notebook: Rs. 120
#   Total: Rs. 520
# Cart 2:
#   Bag: Rs. 800
#   Water Bottle: Rs. 250
#   Total: Rs. 1050
# Combined Cart:
#   Total: Rs. 1570
