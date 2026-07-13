numbers = [100,4,200,1,3,2]
numbers.sort()
current_length = 1
max_lenght = 1

for i in range(0,len(numbers) -1):
    if numbers[i + 1] == numbers[i] + 1:
        current_length += 1
    elif numbers[i + 1] == numbers[i]:
        continue
if current_length > max_lenght:
    max_lenght = current_length
    current_length = 1
print(max_lenght)
        