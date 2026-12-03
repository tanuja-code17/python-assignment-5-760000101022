word = input("Enter word to search: ")
f = open("sample.txt", "r")
data = f.read()
if word in data:
    print("Word found in file.")
else:
    print("Word not found in file.")
f.close()
