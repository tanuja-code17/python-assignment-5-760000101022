f = open("sample.txt", "r")
data = f.read()
words = data.split()
longest = ""
for w in words:
    if len(w) > len(longest):
        longest = w
f.close()
print("Longest word:", longest)
