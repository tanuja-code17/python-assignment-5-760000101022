f = open("demo.txt", "w")
f.write("First write operation\n")
f.close()

f = open("demo.txt", "w")
f.write("Second write operation overwrites data\n")
f.close()

f = open("demo.txt", "r")
print("Content after write mode:")
print(f.read())
f.close()

f = open("demo.txt", "a")
f.write("Third operation appends data\n")
f.close()

f = open("demo.txt", "r")
print("Content after append mode:")
print(f.read())
f.close()
