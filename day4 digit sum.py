num = int(input("Enter a multi digit number(e.g. 123): "))
total = 0
while num > 0:
    digit = num % 10
    total = total + digit
    num //= 10
print("Sum of digits is :", total)