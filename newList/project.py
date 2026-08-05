def get_marks():
    marks_list = []
    print("Enter marks of 10 students:")
    for i in range(1, 11):
        marks = int(input(f"Enter marks of student {i}: "))
        marks_list.append(marks)
    return marks_list

def find_highest(marks):
    highest = marks[0]
    for i in range(1, len(marks)):
        if marks[i] > highest:
            highest = marks[i]
    return highest

def find_lowest(marks):
    lowest = marks[0]
    for i in range(1, len(marks)):
        if marks[i] < lowest:
            lowest = marks[i]
    return lowest

def calculate_average(marks):
    total = 0
    for i in range(len(marks)):
        total = total + marks[i]
    return total / len(marks)

def count_passed(marks):
    passed = 0
    for i in range(len(marks)):
        if marks[i] >= 50:
            passed = passed + 1
    return passed

def marks_above_average(marks, avg):
    above = []
    for i in range(len(marks)):
        if marks[i] > avg:
            above.append(marks[i])
    return above

def search_mark(marks, target):
    for i in range(len(marks)):
        if marks[i] == target:
            return i  # Return position
    return -1  # Not found

# Main program
marks = get_marks()
highest = find_highest(marks)
lowest = find_lowest(marks)
average = calculate_average(marks)
passed = count_passed(marks)
above_avg = marks_above_average(marks, average)

print(f"\nHighest: {highest}")
print(f"Lowest: {lowest}")
print(f"Average: {average:.2f}")
print(f"Passed: {passed}")
print(f"Failed: {10 - passed}")
print(f"Marks above average: {above_avg}")

search = int(input("\nEnter marks to search: "))
pos = search_mark(marks, search)
if pos != -1:
    print(f"Found at position {pos+1}")
else:
    print("Not found")