#Write a program to read a file and store word frequency using dictionary.
file = open("sample.txt").read()
words = file.split()
freq = {}
for w in words:
    freq[w] = freq.get(w,0)+1
print(freq)