#write a program to sort a list without using built_in sort()
nums = [40, 10, 25, 5, 15]

for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i] > nums[j]:
            nums[i], nums[j] = nums[j], nums[i]

print("Sorted list:", nums)