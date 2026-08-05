print("Enter eight numbers: ", end="")
user_list = []
for i in range(1,9):
    user_input = int(input())
    user_list.append(user_input)
new_list = []
for num in user_list:
    if num not in new_list:
        if num % 2 == 0:
            new_list.append(num)
print(new_list)