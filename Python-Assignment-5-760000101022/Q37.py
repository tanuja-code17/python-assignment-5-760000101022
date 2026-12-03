ch = input("Enter starting character: ")
f = open("sample.txt", "r")
for line in f:
    if line.startswith(ch):
        print(line, end="")
f.close()
