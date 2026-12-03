import os

old_file = "temp_rename.txt"
new_file = "renamed_sample.txt"

f = open(old_file, "w")
f.write("Hello, this is the renamed file content.\n")
f.close()

if os.path.exists(new_file):
    os.remove(new_file)

os.rename(old_file, new_file)

f = open(new_file, "r")
print(f.read())
f.close()
