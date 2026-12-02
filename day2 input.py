name = input("Enter your name: ")
marks = int(input("Enter your marks out of 500: "))

percentage = (marks / 500) * 100
print("Hello, " + name + "! Your percentage is: " + str(percentage) + "%")