print("Enter five numbers: ")
new_list = []
for i in range(1,6):
    input_user = int(input())
    if input_user % 2 == 0:
        new_list.append(input_user)
print(new_list)