import os

filename = "file_to_delete.txt"

f = open(filename, "w")
f.write("Temporary file.")
f.close()

os.remove(filename)
print("File deleted successfully.")
