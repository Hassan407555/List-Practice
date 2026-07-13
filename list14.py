numbers = [[1,2],[3,4],[5,[6,7]]]
new_list = []
for i in range(0,len(numbers)):
    for j in range(len(numbers[i])):
        new_list.append(numbers[i][j])
print(new_list)