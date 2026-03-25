#Implement a custom reduce() function without using functools.
def my_reduce(function, lst):
    result = lst[0]
    for item in lst[1:]:
        result = function(result, item)
    return result

nums = [1,2,3,4]
sum_all = my_reduce(lambda a,b: a+b, nums)
print(sum_all)