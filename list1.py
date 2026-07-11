numbers = [12, 5, 30, 18, 7]

max_num = numbers[0]
for num in numbers:
    if max_num < num:
        max_num = num
print(max_num)