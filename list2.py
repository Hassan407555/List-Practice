numbers = [1,2,3,4,5,6]

count_even = 0
count_odd = 0
for num in numbers:
    if num % 2 == 0:
        count_even += 1
    elif num % 2 != 0:
        count_odd += 1
print(count_even)
print(count_odd)