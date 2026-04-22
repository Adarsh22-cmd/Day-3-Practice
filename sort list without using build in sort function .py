numbers = [64, 25, 12, 22, 11]
n = len(numbers)

for i in range(n):
    for j in range(0, n - i - 1):
        if numbers[j] > numbers[j + 1]:
         
            numbers[j], numbers[j+1] = numbers[j+1], numbers[j]

print("Sorted list:", numbers)

# using bubble sort algorithm to sort the list without using built-in sort function