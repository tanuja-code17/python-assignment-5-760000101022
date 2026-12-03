import os

old_file = "old_name.txt"
new_file = "renamed_file.txt"

f = open(old_file, "w")
f.write("Sample content to rename.")
f.close()

if os.path.exists(new_file):
    os.remove(new_file)

os.rename(old_file, new_file)
print("File renamed successfully.")
