#Write a program to find longest substring without repeating characters.
s = "abcabcbb"
max_len = 0
start = 0
used = {}

for i, c in enumerate(s):
    if c in used and used[c] >= start:
        start = used[c] + 1
    used[c] = i
    max_len = max(max_len, i - start + 1)

print("Longest substring length:", max_len)