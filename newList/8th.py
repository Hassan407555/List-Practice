print("Enter six numbers: ")
count = 0
for i in range(1,7):
    input_user = int(input())
    if input_user > 50:
        count = count + 1
print(count)