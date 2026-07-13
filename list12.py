import math
numbers = [1,2,3,4,5,6,7]
chunk_size = 3
stoping_range = math.floor(len(numbers) / chunk_size)
remaining = len(numbers) % 3
stoping_range = stoping_range + remaining

new_list = []
starting = 0
ending = chunk_size

for num in range(0,stoping_range):
    new_list.append(numbers[starting:ending])
    starting = ending
    ending += chunk_size
print(new_list)