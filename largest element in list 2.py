# Sabse bada element dhundho
numbers = [5, 3, 8, 1, 9, 2]

max_val = numbers[0]  # Pehla element assume karo largest

for num in numbers:
    if num > max_val:
        max_val = num  

print("Sabse bada number:", max_val)