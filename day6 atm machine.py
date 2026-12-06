balance = 1000000000  # Starting balance
pin = "8907"

entered_pin = input("Enter your 4-digit ATM PIN: ")

if entered_pin == pin:
    print("Login Successful! Current Balance: Rs.", balance)
    amount = int(input("Enter amount to withdraw: "))

    if amount <= balance and amount > 0:
        balance = balance - amount
        print("Withdrawal Successful! Collect your cash.")
        print("Remaining Balance: Rs.", balance)
    else:
        print("Insufficient Balance or Invalid Amount!")
else:
    print("Wrong PIN! Access Denied.")