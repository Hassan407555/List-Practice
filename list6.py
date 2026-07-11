numbers = [1,2,3,4,5]

k = 4
rotated = [0] * len(numbers)
for i in range(len(numbers)):
    position = (i + k) % len(numbers)
    rotated[i] = numbers[position]
print(rotated)

# split_point = len(numbers) - k
# left = numbers[:split_point]
# right = numbers[split_point]
# rotated = right + left