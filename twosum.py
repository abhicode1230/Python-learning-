def two_sum(nums, target):
    seen = {}  # Dictionary to store number and its index
    
    for i, num in enumerate(nums):
        needed = target - num
        if needed in seen:
            return [seen[needed], i]
        seen[num] = i

# Testing LeetCode Problem #1
numbers = [2, 7, 11, 15]
target_value = 9

result = two_sum(numbers, target_value)
print("List:", numbers, "| Target:", target_value)
print("Output Indices:", result)