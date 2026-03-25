#write a function to check whether two strings are anagrams
def are_anagrams(s1, s2):
    return sorted(s1) == sorted(s2)


str1 = "listen"
str2 = "silent"

if are_anagrams(str1, str2):
    print("Anagrams")
else:
    print("Not Anagrams")