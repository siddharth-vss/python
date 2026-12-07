# Assignment 4 - Q15
# Polymorphism: CashPayment, CardPayment, UPIPayment each have process_payment().

class CashPayment:
    def process_payment(self, amount):
        print("Processing CASH payment of Rs.", amount)
        print("Cash received. Change provided if applicable.")

class CardPayment:
    def process_payment(self, amount):
        print("Processing CARD payment of Rs.", amount)
        print("Card swiped. OTP verified. Payment successful.")

class UPIPayment:
    def process_payment(self, amount):
        print("Processing UPI payment of Rs.", amount)
        print("UPI PIN entered. Payment transferred successfully.")

payment_objects = [CashPayment(), CardPayment(), UPIPayment()]
amount = 2500

print("--- Polymorphism Demo ---")
for payment in payment_objects:
    payment.process_payment(amount)
    print()

# -------Output-------
# --- Polymorphism Demo ---
# Processing CASH payment of Rs. 2500
# Cash received. Change provided if applicable.
#
# Processing CARD payment of Rs. 2500
# Card swiped. OTP verified. Payment successful.
#
# Processing UPI payment of Rs. 2500
# UPI PIN entered. Payment transferred successfully.
