f1 = open("sample.txt", "r")
data = f1.read()
f1.close()

f2 = open("reverse_output.txt", "w")
f2.write(data[::-1])
f2.close()
print("Reversed content written successfully.")
