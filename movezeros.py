def move_zeroes(nums):
    non_zero_list = []
    zero_count = 0
    
    for n in nums:
        if n != 0:
            non_zero_list.append(n)
        else:
            zero_count += 1
            
    # Add all zeroes at the end
    return non_zero_list + ([0] * zero_count)

# Testing LeetCode Problem #283
arr = [0, 1, 0, 3, 12]
print("Original List:", arr)
print("After Moving Zeroes:", move_zeroes(arr))