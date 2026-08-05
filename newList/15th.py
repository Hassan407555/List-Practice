numbers = [10, 20, 30, 40, 50]

def right_rotation(numbers,k):
    n = len(numbers)
    k = k % n

    for i in range(k):
        temp = numbers[-1]
        for i in range(n - 1, 0, -1):
            numbers[i] = numbers[i -1]
        numbers[0] = temp

    print(numbers)
right_rotation(numbers,1)
