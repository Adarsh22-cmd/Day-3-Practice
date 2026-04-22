numbers = [5, 3, 8, 1, 9, 2]
target = 8  
found = False

for i in range(len(numbers)):
    if numbers[i] == target:
        print(target, "mila! Index:", i)
        found = True
        break

if not found:
    print(target, "list mein nahi hai!")