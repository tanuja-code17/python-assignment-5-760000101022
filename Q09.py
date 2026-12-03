word = input("Enter word to search: ")
f = open("sample.txt", "r")
for line in f:
    if word in line:
        print(line, end="")
f.close()
