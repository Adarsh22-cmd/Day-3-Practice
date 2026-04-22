numbers = [5, 3, 8, 1, 9, 2]

first = float('-inf')   
second = float('-inf')

for num in numbers:
    if num > first:
        second = first   
        first = num     # Naya pehla
    elif num != first and num > second:
        second = num   # Second update 

print("Largest:", first)
print("Second Largest:", second)