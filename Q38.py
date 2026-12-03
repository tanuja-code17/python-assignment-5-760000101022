f1 = open("sample.txt", "r")
data = f1.read()
f1.close()

f2 = open("upper_output.txt", "w")
f2.write(data.upper())
f2.close()
print("Converted to uppercase successfully.")
