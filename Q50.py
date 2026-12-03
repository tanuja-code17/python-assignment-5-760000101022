import os

filename = "temp_data.txt"

f = open(filename, "w")
f.write("Name: TANUJA\nBranch: CSE\nRoll Number: 760000101022\n")
f.close()

f = open(filename, "r")
print("File content:")
print(f.read())
f.close()
print("File closed:", f.closed)

os.remove(filename)
print("File deleted successfully.")
