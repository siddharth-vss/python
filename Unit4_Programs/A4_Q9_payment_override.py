# Assignment 4 - Q9
# Parent class Payment. Child classes CreditCardPayment and UPIPayment override make_payment().

class Payment:
    def make_payment(self, amount):
        print("Processing payment of Rs.", amount)

class CreditCardPayment(Payment):
    def make_payment(self, amount):
        print("Processing Credit Card payment of Rs.", amount)
        print("Verifying card details...")
        print("Payment of Rs.", amount, "debited from Credit Card. Success!")

class UPIPayment(Payment):
    def make_payment(self, amount):
        print("Processing UPI payment of Rs.", amount)
        print("Sending OTP to registered mobile...")
        print("Payment of Rs.", amount, "transferred via UPI. Success!")

cc = CreditCardPayment()
upi = UPIPayment()

print("--- Credit Card Payment ---")
cc.make_payment(5000)

print("\n--- UPI Payment ---")
upi.make_payment(1200)

# -------Output-------
# --- Credit Card Payment ---
# Processing Credit Card payment of Rs. 5000
# Payment of Rs. 5000 debited from Credit Card. Success!
# --- UPI Payment ---
# Processing UPI payment of Rs. 1200
# Payment of Rs. 1200 transferred via UPI. Success!
