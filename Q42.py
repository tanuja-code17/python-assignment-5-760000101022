import os

f = open("sample.txt", "r")
print("File Name:", f.name)
print("File Mode:", f.mode)
print("Is Closed:", f.closed)
print("File Size:", os.path.getsize(f.name), "bytes")
f.close()
