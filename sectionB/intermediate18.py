#write a program to read a file and count lines,words,and characters
file = open("sample.txt", "r")

text = file.read()
lines = text.count("\n") + 1
words = len(text.split())
characters = len(text)

print("Lines:", lines)
print("Words:", words)
print("Characters:", characters)

file.close()