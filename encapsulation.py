class StudentFee:
    def __init__(self, name, total_fee):
        self.name = name
        self.__paid_fee = 0          # Private variable (cannot be changed directly)
        self.total_fee = total_fee

    def pay_fee(self, amount):
        if amount > 0 and (self.__paid_fee + amount) <= self.total_fee:
            self.__paid_fee += amount
            print(f"Payment of Rs. {amount} accepted for {self.name}!")
        else:
            print("Invalid amount or exceeds total fee!")

    def show_status(self):
        pending = self.total_fee - self.__paid_fee
        print(f"Student: {self.name} | Paid: Rs. {self.__paid_fee} | Pending: Rs. {pending}")

# Testing Encapsulation
s1 = StudentFee("Abhishek", 15000)
s1.pay_fee(5000)
s1.show_status()