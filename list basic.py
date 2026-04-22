# list ek dabba hai jisme abb sari chij ek sath rakh sakte ho

numbers = [5, 3, 8, 1, 9, 2]
names = ["Rahul", "Priya", "Aman"]

# Index se element access karo (0 se shuru hota hai)
print(numbers[0])   # Output: 5  (pehla element)
print(numbers[2])   # Output: 8  (teesra element)
print(numbers[-1])  # Output: 2  (aakhri element)

# List ki length
print(len(numbers))  # Output: 6


# loop se list ke elements print karo
for num in numbers:
    print(num)