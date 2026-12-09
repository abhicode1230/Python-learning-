def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

# Checking numbers from 1 to 20 using our function
print("Prime numbers between 1 and 20:")
for n in range(1, 21):
    if is_prime(n):
        print(n, end=" ")