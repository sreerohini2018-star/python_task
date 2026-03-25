#write a program to find the second largest number in a list
number = [10, 25, 40, 40, 15, 25]
unique_num = list(set(number))
unique_num.sort(reverse=True)

if len(unique_num) >= 2:
    print("Second largest number:", unique_num[1])