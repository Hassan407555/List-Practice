print("Enter five elements: ")
new_list = []
for i in range(1,6):
    user_input = int(input())
    new_list.append(user_input)

largest_element = -1
for i in range(0,5):
    if largest_element < new_list[i]:
        largest_element = new_list[i]
print("Largest element is: ",largest_element)