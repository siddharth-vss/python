# Assignment 4 - Q10
# Duck typing using EmailNotification and SMSNotification with a common send() method.

class EmailNotification:
    def send(self, message):
        print("Sending EMAIL:", message)
        print("Email delivered to inbox.")

class SMSNotification:
    def send(self, message):
        print("Sending SMS:", message)
        print("SMS delivered to mobile.")

def notify(notification_obj, message):
    notification_obj.send(message)

email = EmailNotification()
sms = SMSNotification()

print("--- Duck Typing Demo ---")
notify(email, "Your order has been placed.")
print()
notify(sms, "Your OTP is 482910.")

# -------Output-------
# --- Duck Typing Demo ---
# Sending EMAIL: Your order has been placed.
# Email delivered to inbox.
# Sending SMS: Your OTP is 482910.
# SMS delivered to mobile.
