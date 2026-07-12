numbers = [1,2,4,5]
n = len(numbers) + 1
expected_sum = n * (n + 1)/2
actual_sum = 0

for i in range(len(numbers)):
    actual_sum += numbers[i]
remaining = expected_sum - actual_sum
print(remaining)