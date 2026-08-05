print("Enter five numbers: ",end= "")
new_list = []
for i in range(1,6):
    input_user = int(input())
    new_list.append(input_user)
print("Enter element to search: ",end ="")
user_input = int(input())
for element in new_list:
    if user_input in new_list:
        print(user_input, "exist in the list")
        break
    else:
        print("Element not found")
        break
