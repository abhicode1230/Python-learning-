numbers = [45, 82, 19, 94, 67, 88, 94]

# Step 1: Remove duplicates using set() and convert back to list
unique_nums = list(set(numbers))

# Step 2: Sort the list in ascending order
unique_nums.sort()

print("Original List:", numbers)
print("Second Largest Number:", unique_nums[-2])