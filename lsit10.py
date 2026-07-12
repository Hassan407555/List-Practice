a = [1,2,3,4]
b = [3,4,5,6]

new_list = []

for i in range(len(a)):
    for j in range(len(b)):
        if a[i] == b[j]:
            new_list.append(a[i])
print(new_list)