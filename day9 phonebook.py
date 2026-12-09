contacts = {
    "Abhishek": "123-456-7890",
    "rahul": "987-654-3210",
    "aman": "555-555-5555",
}

name = input("Enter the name of the contact you want to look up: ")
if name in contacts:
    print(f"{name}'s phone number is: {contacts[name]}")
else:
    print(f"Contact for {name} not found.")