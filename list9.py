string = ["AI","Python","AI","n8n","Python"]
char_dict = {}

for char in string:
    if char not in char_dict:
        char_dict[char] = 1
    else:
        char_dict[char] += 1

for key, value in char_dict.items():
    print(f"{key} : {value}")