names = ["TANUJA", "Rahul", "Pooja", "Amit", "Neha"]
f = open("students.txt", "w")
for name in names:
    f.write(name + "\n")
f.close()
print("Student names written successfully.")
