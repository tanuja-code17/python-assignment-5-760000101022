lines = ["Line 1: Learning Python\n", "Line 2: File Handling\n", "Line 3: VMSBUTU Dehradun\n"]
f = open("output.txt", "w")
f.writelines(lines)
f.close()
print("Lines written successfully.")
