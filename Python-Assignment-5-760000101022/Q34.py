word = input("Enter word to count: ")
f = open("sample.txt", "r")
data = f.read()
words = data.split()
count = 0
for w in words:
    if w.lower() == word.lower():
        count = count + 1
f.close()
print("Occurrences of", word, ":", count)
