class UPIPayment:
    def pay(self, amount):
        print(f"Paid Rs. {amount} successfully via UPI QR Code.")

class CardPayment:
    def pay(self, amount):
        print(f"Paid Rs. {amount} successfully via Debit/Credit Card.")

# Same method name 'pay()' behaving differently for different objects
for payment_method in [UPIPayment(), CardPayment()]:
    payment_method.pay(2500)