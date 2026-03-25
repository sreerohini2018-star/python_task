#write a program to remove duplicates from a list
nums = [1, 2, 2, 3, 4, 4, 5]

unique_nums = list(set(nums))

print("List without duplicates:", unique_nums)

#or

nums = [1, 2, 2, 3, 4, 4, 5]
unique_nums = []

for n in nums:
    if n not in unique_nums:
        unique_nums.append(n)

print("List without duplicates:", unique_nums)