students = ["Abhishek", "Bob", "Charlie", "David", "Eve"]
search_name = input("Enter the name to search: ")

if search_name in students:
    print(f"{search_name} is present in the list.")
else:
    print(f"{search_name} is not present in the list.")