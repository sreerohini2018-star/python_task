#write a program to merge two lists and remove duplicates
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

merged = list1 + list2
unique_list = []

for item in merged:
    if item not in unique_list:
        unique_list.append(item)

print("Merged list without duplicates:", unique_list)