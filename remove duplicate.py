numbers = [1, 2, 3, 2, 4, 1, 5]

unique = []  # Khali list

for num in numbers:
    if num not in unique:  # Agar pehle se nahi hai
        unique.append(num)   # To add 

print("Original:", numbers)
print("Unique:", unique)