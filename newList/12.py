print("Enter five elements: ")
new_list = []
for i in range(1,6):
    user_input = int(input())
    new_list.append(user_input)

smallest_element = -1
for i in range(0,5):
    if smallest_element > new_list[i]:
        smallest_element = new_list[i]
print("Smallest element is: ",smallest_element)