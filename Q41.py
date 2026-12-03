import os

name = input("Enter file name: ")
if os.path.exists(name):
    print("File exists.")
else:
    print("File does not exist.")
