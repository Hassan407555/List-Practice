numbers = [455,901,335,200,6000]

max_num = numbers[0]
second_max = 0

for num in numbers:
    if num > max_num:
        max_num = num
    elif num > second_max:
        second_max = num
print(second_max)