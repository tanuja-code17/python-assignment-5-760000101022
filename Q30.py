f = open("sample.txt", "r")
print("Is file closed before calling close():", f.closed)
f.close()
print("Is file closed after calling close():", f.closed)
