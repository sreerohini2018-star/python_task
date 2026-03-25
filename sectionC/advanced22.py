#Write a program to read a file and store word frequency using dictionary.
file = open("sample.txt", "r")
text = file.read()

words = text.split()
count = {}

for w in words:
    count[w] = count.get(w, 0) + 1

print(count)