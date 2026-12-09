def calculate_total_fee(course_fee):
    gst = course_fee * 0.18
    total = course_fee + gst
    return total

# Calling the function for different courses
python_fee = calculate_total_fee(5000)
fullstack_fee = calculate_total_fee(12000)

print("Python Course Total Fee (with GST): Rs.", python_fee)
print("Full-Stack Course Total Fee (with GST): Rs.", fullstack_fee)